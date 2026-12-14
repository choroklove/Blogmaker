"""drafts/<blog>/ 의 status: draft 글을 Blogger 에 올립니다.

기본은 Blogger '임시저장'(비공개)으로만 올립니다. Blogger 관리 화면에서 읽어 보고 직접 '게시'를 누르세요.
바로 공개하려면 --live 를 주거나 환경 변수 PUBLISH_MODE=live 로 설정합니다.

사용법:
    python -m scripts.publish --blog ko
    python -m scripts.publish --blog en --limit 1
    python -m scripts.publish --blog ko --dry-run   # 실제로 올리지 않고 대상만 확인
"""
from __future__ import annotations

import argparse
import datetime as dt
import os
import sys
import time

import markdown

from scripts.common import ROOT, list_drafts, load_blog_config


def to_html(body_md: str) -> str:
    return markdown.markdown(body_md, extensions=["tables", "fenced_code", "sane_lists"])


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--blog", required=True)
    parser.add_argument("--limit", type=int, default=0, help="이번에 올릴 최대 글 수 (0 = 전부)")
    parser.add_argument("--live", action="store_true", help="임시저장이 아니라 바로 공개 게시")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--delay", type=float, default=float(os.environ.get("UPLOAD_DELAY", "20")),
                        help="글 하나를 올린 뒤 기다리는 시간(초). Blogger 요청 한도를 넘지 않게 합니다.")
    args = parser.parse_args()

    live = args.live or os.environ.get("PUBLISH_MODE", "draft").lower() == "live"
    cfg = load_blog_config(args.blog)
    targets = [d for d in list_drafts(ROOT / cfg["drafts_dir"]) if d.meta.get("status") == "draft"]
    if args.limit:
        targets = targets[: args.limit]
    if not targets:
        print(f"[{args.blog}] 올릴 글이 없습니다 (status: draft 인 파일 없음).")
        return 0

    mode = "공개 게시" if live else "Blogger 임시저장"
    if args.dry_run:
        for d in targets:
            print(f"[dry-run] {mode} 예정: {d.path.relative_to(ROOT)} — {d.meta.get('title')}")
        return 0

    from scripts.publishers import get_publisher
    from scripts.publishers.blogger import RateLimited

    publisher = get_publisher(cfg)
    failures = 0
    for i, d in enumerate(targets):
        if i:
            time.sleep(args.delay)
        try:
            result = publisher.publish(
                title=d.meta["title"],
                html=to_html(d.body),
                labels=d.meta.get("labels", []),
                as_draft=not live,
            )
        except RateLimited as exc:
            left = len(targets) - i
            print(f"  ! Blogger 요청 한도에 걸려 남은 {left}개 글은 다음 실행(매일 오전 10시)에 올립니다. {exc}", file=sys.stderr)
            break
        except RuntimeError as exc:
            print(f"  ✗ {d.path.name}: {exc}", file=sys.stderr)
            failures += 1
            continue
        d.meta.update(
            status="uploaded_draft" if result.is_draft else "published",
            post_id=result.post_id,
            post_url=result.url,
            uploaded_at=dt.datetime.now(dt.timezone.utc).isoformat(timespec="seconds"),
        )
        d.save()
        print(f"  ✓ {mode}: {d.meta['title']} {result.url}")

    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
