"""공통 유틸: 설정 로드, 초안(Markdown + YAML 머리말) 읽기/쓰기."""
from __future__ import annotations

import re
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path

import yaml

ROOT = Path(__file__).resolve().parent.parent
CONFIG_PATH = ROOT / "config" / "blogs.yaml"


def load_blog_config(blog: str) -> dict:
    config = yaml.safe_load(CONFIG_PATH.read_text(encoding="utf-8"))
    blogs = config.get("blogs", {})
    if blog not in blogs:
        raise SystemExit(f"config/blogs.yaml 에 '{blog}' 블로그 설정이 없습니다. 가능한 값: {', '.join(blogs)}")
    return blogs[blog]


def slugify(text: str, max_len: int = 60) -> str:
    """파일 이름용 슬러그. 한글은 그대로 두고 공백/특수문자만 정리합니다."""
    text = unicodedata.normalize("NFC", text).strip().lower()
    text = re.sub(r"[^\w\s-]", "", text)
    text = re.sub(r"[\s_-]+", "-", text).strip("-")
    return text[:max_len] or "post"


@dataclass
class Draft:
    path: Path
    meta: dict = field(default_factory=dict)
    body: str = ""

    @classmethod
    def load(cls, path: Path) -> "Draft":
        raw = path.read_text(encoding="utf-8")
        match = re.match(r"^---\n(.*?)\n---\n?(.*)$", raw, re.DOTALL)
        if not match:
            return cls(path=path, meta={}, body=raw)
        return cls(path=path, meta=yaml.safe_load(match.group(1)) or {}, body=match.group(2).lstrip("\n"))

    def save(self) -> None:
        front = yaml.safe_dump(self.meta, allow_unicode=True, sort_keys=False).strip()
        self.path.parent.mkdir(parents=True, exist_ok=True)
        self.path.write_text(f"---\n{front}\n---\n\n{self.body.strip()}\n", encoding="utf-8")


def list_drafts(drafts_dir: Path) -> list[Draft]:
    return [Draft.load(p) for p in sorted(drafts_dir.glob("*.md"))]


def parse_topics(topics_file: Path) -> list[tuple[str, str]]:
    """topics 파일을 (주제, 추가 지시) 목록으로 읽습니다."""
    topics = []
    for line in topics_file.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        topic, _, notes = line.partition("|")
        topics.append((topic.strip(), notes.strip()))
    return topics
