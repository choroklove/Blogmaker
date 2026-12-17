"""drafts/<blog>/ 의 status: draft 글을 Blogger 에 올립니다.

기본은 Blogger '임시저장'(비공개)으로만 올립니다. Blogger 관리 화면에서 읽어 보고 직접 '게시'를 누르세요.
바로 공개하려면 --live 를 주거나 환경 변수 PUBLISH_MODE=live 로 설정합니다.

사용법:
    python -m scripts.publish --blog ko
    python -m scripts.publish --blog en --limit 1
    python -m scripts.publish --blog ko --dry-run   # 실제로 올리지 않고 대상만 확인

한 번 실행할 때 블로그마다 config/blogs.yaml 의 upload_per_run 개(기본 1개)만 올립니다.
Blogger 는 짧은 시간에 글이 몰리면 새 글을 막는 경우가 있어, 하루 여러 번 나눠 올립니다.
업로드가 MAX_ATTEMPTS 번 실패한 글은 status: upload_failed 로 바꾸고 더 시도하지 않습니다.
(다시 시도하려면 status 를 draft 로 바꾸고 upload_attempts 를 지우세요.)
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
import time

import markdown

from scripts.common import ROOT, list_drafts, load_blog_config


MAX_ATTEMPTS = 3

IMG_STYLE = 'style="display:block;max-width:100%;height:auto;margin:1em auto;" loading="lazy"'


def to_html(body_md: str) -> str:
    html = markdown.markdown(body_md, extensions=["tables", "fenced_code", "sane_lists"])
    # 사진이 블로그 폭을 넘지 않고 가운데에 보이도록 스타일을 붙입니다.
    return html.replace("<img ", f"<img {IMG_STYLE} ")


def _write_summary(title: str, labels: list) -> None:
    """이메일로 보낸 글의 라벨을 GitHub Actions 실행 요약 화면에 표로 남깁니다."""
    path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not path:
        return
    first = not os.path.exists(path) or os.path.getsize(path) == 0
    with open(path, "a", encoding="utf-8") as f:
        if first:
            f.write("### 이메일로 보낸 글: Blogger 에서 붙일 라벨\n\n| 제목 | 라벨 (복사해서 붙여 넣기) |\n|---|---|\n")
        f.write(f"| {title} | {', '.join(str(x) for x in labels)} |\n")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--blog", required=True)
    parser.add_argument("--limit", type=int, default=None,
                        help="이번에 올릴 최대 글 수 (기본: blogs.yaml 의 upload_per_run, 0 = 전부)")
    parser.add_argument("--live", action="store_true", help="임시저장이 아니라 바로 공개 게시")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--delay", type=float, default=float(os.environ.get("UPLOAD_DELAY", "20")),
                        help="글 하나를 올린 뒤 기다리는 시간(초). Blogger 요청 한도를 넘지 않게 합니다.")
    args = parser.parse_args()

    live = args.live or os.environ.get("PUBLISH_MODE", "draft").lower() == "live"
    cfg = load_blog_config(args.blog)
    if cfg.get("upload_enabled", True) is False:
        print(f"::notice::[{args.blog}] config/blogs.yaml 에서 upload_enabled: false 라서 업로드를 건너뜁니다. "
              "Blogger 에 직접 붙여 넣으려면 python -m scripts.export_html --blog " + args.blog + " 를 쓰세요.")
        return 0
    # draft = 새로 올릴 글, needs_update = 이미 올린 글(post_id 있음)의 내용을 Blogger 에서 고칠 글
    targets = [d for d in list_drafts(ROOT / cfg["drafts_dir"]) if d.meta.get("status") in ("draft", "needs_update")]
    # 실패한 적이 적은 글부터 올려서, 계속 막히는 글 하나가 다른 글을 가로막지 않게 합니다.
    targets.sort(key=lambda d: int(d.meta.get("upload_attempts") or 0))
    limit = args.limit if args.limit is not None else int(cfg.get("upload_per_run", 1))
    if limit:
        targets = targets[:limit]
    if not targets:
        print(f"[{args.blog}] 올릴 글이 없습니다 (status: draft 또는 needs_update 인 파일 없음).")
        return 0

    mode = "공개 게시" if live else "Blogger 임시저장"
    if args.dry_run:
        for d in targets:
            action = "Blogger 글 수정" if d.meta.get("status") == "needs_update" else mode
            print(f"[dry-run] {action} 예정: {d.path.relative_to(ROOT)} — {d.meta.get('title')}")
        return 0

    from scripts.publishers import get_publisher
    from scripts.publishers.blogger import RateLimited

    publisher = get_publisher(cfg)
    gave_up = 0
    failed = 0
    uploaded = 0
    for i, d in enumerate(targets):
        if i:
            time.sleep(args.delay)
        updating = d.meta.get("status") == "needs_update"
        try:
            if updating:
                if not d.meta.get("post_id"):
                    raise RuntimeError("status: needs_update 인데 post_id 가 없습니다.")
                result = publisher.update(
                    post_id=str(d.meta["post_id"]),
                    title=d.meta["title"],
                    html=to_html(d.body),
                    labels=d.meta.get("labels", []),
                )
            else:
                result = publisher.publish(
                    title=d.meta["title"],
                    html=to_html(d.body),
                    labels=d.meta.get("labels", []),
                    as_draft=not live,
                )
        except RateLimited as exc:
            left = len(targets) - i
            print(f"::warning::Blogger 요청 한도에 걸려 남은 {left}개 글은 다음 예약 실행에 올립니다. {exc}")
            break
        except RuntimeError as exc:
            attempts = int(d.meta.get("upload_attempts") or 0) + 1
            d.meta["upload_attempts"] = attempts
            d.meta["upload_error"] = str(exc).splitlines()[0][:200]
            d.meta["last_attempt_at"] = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
            if attempts >= MAX_ATTEMPTS:
                d.meta["status"] = "upload_failed"
                gave_up += 1
                print(f"::error::{d.path.name}: {attempts}번 실패해서 자동 업로드를 멈춥니다. Blogger 에 직접 올리거나 "
                      f"status 를 draft 로 되돌리세요. {d.meta['upload_error']}")
            else:
                print(f"::warning::{d.path.name}: 업로드 실패 ({attempts}/{MAX_ATTEMPTS}), 다음 실행에 다시 시도합니다. "
                      f"{d.meta['upload_error']}")
            d.save()
            failed += 1
            continue
        now = dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds")
        if result.via == "email":
            # 메일로 보낸 글은 Blogger 글 ID 를 알 수 없어서 status: emailed 로만 기록합니다(다시 보내지 않음).
            d.meta["status"] = "emailed"
        else:
            d.meta.update(
                status="uploaded_draft" if result.is_draft else "published",
                post_id=result.post_id,
                post_url=result.url or d.meta.get("post_url", ""),
            )
        d.meta["updated_at" if updating else "uploaded_at"] = now
        for key in ("upload_attempts", "upload_error", "last_attempt_at"):
            d.meta.pop(key, None)
        d.save()
        uploaded += 1
        if result.via == "email":
            _write_summary(d.meta["title"], d.meta.get("labels", []))
        label = "Blogger 글 수정" if updating else ("이메일로 게시" if result.via == "email" else mode)
        print(f"  ✓ {label}: {d.meta['title']} {result.url}")

    # 일부만 실패하면 경고로만 남깁니다. 한 편도 못 올렸거나 포기한 글이 생기면 실행을 실패로 표시해서
    # "성공" 표시만 보고 글이 올라갔다고 오해하지 않게 합니다.
    if gave_up or (failed and not uploaded):
        print(f"::error::[{args.blog}] 이번 실행에서 글을 올리지 못했습니다. 위 경고의 Blogger 오류를 확인하세요.")
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
