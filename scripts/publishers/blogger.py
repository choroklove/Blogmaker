"""Google Blogger API v3 발행기 (OAuth 리프레시 토큰 방식).

필요한 환경 변수 (GitHub Secrets):
    GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REFRESH_TOKEN
    블로그 ID 는 config/blogs.yaml 의 blog_id_env 가 가리키는 변수 (예: BLOGGER_BLOG_ID_KO)
"""
from __future__ import annotations

import os

import requests

from scripts.publishers.base import Publisher, PublishResult

TOKEN_URL = "https://oauth2.googleapis.com/token"
API_BASE = "https://www.googleapis.com/blogger/v3"


def _require_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"환경 변수 {name} 이(가) 비어 있습니다. README 의 'GitHub Secrets 등록' 단계를 확인하세요.")
    return value


class BloggerPublisher(Publisher):
    def __init__(self, blog_id: str):
        self.blog_id = blog_id
        self._token: str | None = None

    @classmethod
    def from_config(cls, cfg: dict) -> "BloggerPublisher":
        return cls(blog_id=_require_env(cfg["blog_id_env"]))

    def _access_token(self) -> str:
        if self._token is None:
            resp = requests.post(
                TOKEN_URL,
                data={
                    "client_id": _require_env("GOOGLE_CLIENT_ID"),
                    "client_secret": _require_env("GOOGLE_CLIENT_SECRET"),
                    "refresh_token": _require_env("GOOGLE_REFRESH_TOKEN"),
                    "grant_type": "refresh_token",
                },
                timeout=30,
            )
            if resp.status_code != 200:
                raise RuntimeError(
                    f"Google 토큰 갱신 실패 ({resp.status_code}): {resp.text}\n"
                    "리프레시 토큰이 만료되었을 수 있습니다. README 의 '리프레시 토큰 다시 받기'를 참고하세요."
                )
            self._token = resp.json()["access_token"]
        return self._token

    def publish(self, *, title: str, html: str, labels: list[str], as_draft: bool) -> PublishResult:
        resp = requests.post(
            f"{API_BASE}/blogs/{self.blog_id}/posts/",
            params={"isDraft": "true" if as_draft else "false"},
            headers={"Authorization": f"Bearer {self._access_token()}"},
            json={"kind": "blogger#post", "title": title, "content": html, "labels": labels},
            timeout=60,
        )
        if resp.status_code not in (200, 201):
            raise RuntimeError(f"Blogger 업로드 실패 ({resp.status_code}): {resp.text}")
        data = resp.json()
        return PublishResult(post_id=data["id"], url=data.get("url", ""), is_draft=as_draft)
