"""Google Blogger API v3 발행기 (OAuth 리프레시 토큰 방식).

필요한 환경 변수 (GitHub Secrets):
    GOOGLE_CLIENT_ID, GOOGLE_CLIENT_SECRET, GOOGLE_REFRESH_TOKEN
    블로그 ID 는 config/blogs.yaml 의 blog_id_env 가 가리키는 변수 (예: BLOGGER_BLOG_ID_KO)
"""
from __future__ import annotations

import os
import time

import requests

from scripts.publishers.base import Publisher, PublishResult

TOKEN_URL = "https://oauth2.googleapis.com/token"
API_BASE = "https://www.googleapis.com/blogger/v3"

# 429(요청 한도 초과)·5xx 일 때 다시 시도하기 전 기다리는 시간(초)
RETRY_WAITS = (30, 90, 180)


class RateLimited(RuntimeError):
    """Blogger 요청 한도(429)를 다시 시도해도 넘지 못했을 때. 남은 글은 다음 실행으로 미룹니다."""


def _require_env(name: str) -> str:
    value = os.environ.get(name, "").strip()
    if not value:
        raise SystemExit(f"환경 변수 {name} 이(가) 비어 있습니다. README 의 'GitHub Secrets 등록' 단계를 확인하세요.")
    return value


def _error_message(resp: requests.Response) -> str:
    """Google 오류 응답(JSON)에서 한 줄짜리 메시지만 꺼냅니다."""
    try:
        err = resp.json().get("error", {})
        return f"{err.get('status', '')} {err.get('message', '')}".strip() or resp.text[:200]
    except ValueError:
        return resp.text[:200]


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

    def _send(self, method: str, url: str, *, params: dict, body: dict) -> dict:
        for attempt in range(len(RETRY_WAITS) + 1):
            resp = requests.request(
                method,
                url,
                params=params,
                headers={"Authorization": f"Bearer {self._access_token()}"},
                json=body,
                timeout=60,
            )
            if resp.status_code in (200, 201):
                return resp.json()
            retryable = resp.status_code == 429 or resp.status_code >= 500
            if not retryable or attempt == len(RETRY_WAITS):
                break
            wait = RETRY_WAITS[attempt]
            print(f"    Blogger 응답 {resp.status_code}, {wait}초 뒤 다시 시도합니다 ({attempt + 1}/{len(RETRY_WAITS)})")
            time.sleep(wait)
        if resp.status_code == 429:
            raise RateLimited(f"Blogger 요청 한도 초과 (429): {_error_message(resp)}")
        raise RuntimeError(f"Blogger 요청 실패 ({resp.status_code}): {_error_message(resp)}")

    def publish(self, *, title: str, html: str, labels: list[str], as_draft: bool) -> PublishResult:
        data = self._send(
            "POST",
            f"{API_BASE}/blogs/{self.blog_id}/posts/",
            params={"isDraft": "true" if as_draft else "false"},
            body={"kind": "blogger#post", "title": title, "content": html, "labels": labels},
        )
        return PublishResult(post_id=data["id"], url=data.get("url", ""), is_draft=as_draft)

    def update(self, *, post_id: str, title: str, html: str, labels: list[str]) -> PublishResult:
        # patch 는 보낸 항목만 바꾸고, 임시저장/공개 상태는 건드리지 않습니다.
        data = self._send(
            "PATCH",
            f"{API_BASE}/blogs/{self.blog_id}/posts/{post_id}",
            params={},
            body={"title": title, "content": html, "labels": labels},
        )
        return PublishResult(
            post_id=data.get("id", post_id),
            url=data.get("url", ""),
            is_draft=data.get("status", "DRAFT") != "LIVE",
        )
