"""Claude API 로 블로그 글 초안을 만들어 drafts/<blog>/ 에 Markdown 으로 저장합니다.

사용법:
    python -m scripts.generate --blog ko            # 다음 주제 1개
    python -m scripts.generate --blog en --count 2  # 다음 주제 2개
    python -m scripts.generate --blog ko --topic "직접 지정한 주제"
"""
from __future__ import annotations

import argparse
import datetime as dt
import json
import os
import sys

import anthropic

from scripts.common import ROOT, Draft, list_drafts, load_blog_config, parse_topics, slugify

MODEL = os.environ.get("CLAUDE_MODEL", "claude-opus-5-5")
EFFORT = os.environ.get("CLAUDE_EFFORT", "high")

POST_SCHEMA = {
    "type": "object",
    "properties": {
        "title": {"type": "string", "description": "검색에 잘 걸리면서도 낚시성이 아닌 제목"},
        "description": {"type": "string", "description": "검색 결과에 보일 150자 내외 요약 (meta description)"},
        "labels": {"type": "array", "items": {"type": "string"}, "description": "Blogger 라벨 3~5개"},
        "body_markdown": {"type": "string", "description": "본문 (Markdown, H1 제목 제외, ## 소제목부터)"},
    },
    "required": ["title", "description", "labels", "body_markdown"],
    "additionalProperties": False,
}

SYSTEM_PROMPT = """You write long-form blog posts for a personal blog that runs Google AdSense.
AdSense and Google Search reject thin, mass-produced or copied content, so every post must be
genuinely useful to a real reader who searched for this topic.

Rules:
- Write entirely in the requested language, in a natural, friendly voice a native speaker would use.
- Give concrete, actionable value: step-by-step instructions, worked examples, checklists, comparisons,
  common mistakes. Prefer specifics over generic filler. No keyword stuffing.
- Do not invent personal experiences, testimonials, quotes, statistics, prices, laws or dates.
  If a number would help but you are not certain of it, describe how the reader can check it instead,
  and mark anything time-sensitive with a short note like "(작성 시점 기준, 최신 정보 확인 필요)" or
  "(check current figures)".
- No medical, legal or financial guarantees; add a one-line disclaimer when the topic touches those areas.
- Structure: a short hook intro (no heading), 4-7 sections with ## headings (### where useful),
  a short FAQ section with 3-5 questions, and a brief conclusion. Use lists and tables where they help.
- Do not include the title as a heading in the body, and do not mention that the post was written by AI
  or reference these instructions."""


def build_prompt(topic: str, notes: str, cfg: dict) -> str:
    lang_name = {"ko": "Korean (한국어)", "en": "English"}.get(cfg["language"], cfg["language"])
    lines = [
        f"Topic: {topic}",
        f"Language: {lang_name}",
        f"Audience: {cfg.get('audience', 'general readers')}",
        f"Minimum body length: {cfg.get('min_chars', 3000)} characters.",
    ]
    if notes:
        lines.append(f"Extra instructions from the blog owner: {notes}")
    return "\n".join(lines)


def generate_post(client: anthropic.Anthropic, topic: str, notes: str, cfg: dict) -> dict:
    with client.beta.messages.stream(
        model=MODEL,
        max_tokens=64000,
        betas=["server-side-fallback-2026-07-01"],
        fallbacks="default",  # 안전 필터가 거절하면 서버가 다른 모델로 자동 재시도
        thinking={"type": "adaptive"},
        output_config={"effort": EFFORT, "format": {"type": "json_schema", "schema": POST_SCHEMA}},
        system=SYSTEM_PROMPT,
        messages=[{"role": "user", "content": build_prompt(topic, notes, cfg)}],
    ) as stream:
        message = stream.get_final_message()

    if message.stop_reason == "refusal":
        raise RuntimeError(f"Claude 가 이 주제의 작성을 거절했습니다: {topic}")
    if message.stop_reason == "max_tokens":
        raise RuntimeError(f"출력이 너무 길어 잘렸습니다: {topic}")
    text = next(b.text for b in message.content if b.type == "text")
    return json.loads(text)


def pending_topics(cfg: dict) -> list[tuple[str, str]]:
    done = {d.meta.get("topic") for d in list_drafts(ROOT / cfg["drafts_dir"])}
    return [(t, n) for t, n in parse_topics(ROOT / cfg["topics_file"]) if t not in done]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--blog", required=True, help="config/blogs.yaml 의 블로그 키 (예: ko, en)")
    parser.add_argument("--count", type=int, default=1, help="만들 글 수 (기본 1)")
    parser.add_argument("--topic", help="topics 파일 대신 이 주제로 바로 작성")
    args = parser.parse_args()

    cfg = load_blog_config(args.blog)
    queue = [(args.topic, "")] if args.topic else pending_topics(cfg)[: args.count]
    if not queue:
        print(f"[{args.blog}] 남은 주제가 없습니다. {cfg['topics_file']} 에 주제를 추가하세요.")
        return 0

    client = anthropic.Anthropic()  # ANTHROPIC_API_KEY 환경 변수 사용
    failures = 0
    for topic, notes in queue:
        print(f"[{args.blog}] 작성 중: {topic}")
        try:
            post = generate_post(client, topic, notes, cfg)
        except (RuntimeError, anthropic.APIError, json.JSONDecodeError) as exc:
            print(f"  ✗ 실패: {exc}", file=sys.stderr)
            failures += 1
            continue

        body = post["body_markdown"].strip()
        min_chars = cfg.get("min_chars", 0)
        status = "draft" if len(body) >= min_chars else "needs_review"
        today = dt.date.today().isoformat()
        draft = Draft(
            path=ROOT / cfg["drafts_dir"] / f"{today}-{slugify(post['title'])}.md",
            meta={
                "title": post["title"].strip(),
                "description": post["description"].strip(),
                "labels": [l.strip() for l in post["labels"] if l.strip()][:5],
                "topic": topic,
                "language": cfg["language"],
                "created": today,
                "model": MODEL,
                "status": status,  # draft → publish 대상 / needs_review → 사람이 확인 후 draft 로 바꾸기
            },
            body=body,
        )
        draft.save()
        note = "" if status == "draft" else f" (본문 {len(body)}자 < 기준 {min_chars}자, 검토 필요)"
        print(f"  ✓ 저장: {draft.path.relative_to(ROOT)}{note}")

    return 1 if failures and failures == len(queue) else 0


if __name__ == "__main__":
    sys.exit(main())
