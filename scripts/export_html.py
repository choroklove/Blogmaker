"""Blogger 에 직접 붙여 넣을 HTML 파일을 만듭니다 (자동 업로드가 막혔을 때).

사용법:
    python -m scripts.export_html --blog en              # status: draft 인 글만
    python -m scripts.export_html --blog en --all-new    # draft + emailed(메일로 보냈지만 반송됐을 수 있는 글)
결과: export/<blog>/<파일이름>.html (글 본문 HTML 만) 과 export/<blog>/목록.md (제목·라벨·파일)
Blogger 글 편집 화면에서 제목을 넣고, 'HTML 보기'로 바꾼 뒤 .html 파일 내용을 통째로 붙여 넣고, 라벨을 넣으세요.
"""
from __future__ import annotations

import argparse
from scripts.common import ROOT, list_drafts, load_blog_config
from scripts.publish import to_html


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--blog", required=True)
    parser.add_argument("--all-new", action="store_true", help="status: emailed 인 글도 포함")
    parser.add_argument("--out", default=str(ROOT / "export"))
    args = parser.parse_args()

    cfg = load_blog_config(args.blog)
    wanted = {"draft", "emailed"} if args.all_new else {"draft"}
    out_dir = __import__("pathlib").Path(args.out) / args.blog
    out_dir.mkdir(parents=True, exist_ok=True)
    rows = []
    for d in list_drafts(ROOT / cfg["drafts_dir"]):
        if d.meta.get("status") not in wanted:
            continue
        path = out_dir / (d.path.stem + ".html")
        path.write_text(to_html(d.body) + "\n", encoding="utf-8")
        labels = ", ".join(str(x) for x in d.meta.get("labels", []))
        rows.append(f"## {d.meta.get('title', '')}\n\n- 파일: `{path.name}`\n- 라벨: `{labels}`\n- 상태: {d.meta.get('status')}\n")
        print(f"{d.meta.get('status')}: {path}")
    (out_dir / "목록.md").write_text("# Blogger 에 직접 붙여 넣을 글\n\n" + "\n".join(rows), encoding="utf-8")

if __name__ == "__main__":
    main()
