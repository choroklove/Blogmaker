"""발행 플랫폼 공통 인터페이스. 나중에 WordPress 로 옮길 때 이 인터페이스만 구현하면 됩니다."""
from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


@dataclass
class PublishResult:
    post_id: str
    url: str
    is_draft: bool
    via: str = "api"  # "api" 또는 "email" (이메일로 보낸 글은 post_id 가 없습니다)


class Publisher(ABC):
    @abstractmethod
    def publish(self, *, title: str, html: str, labels: list[str], as_draft: bool) -> PublishResult:
        """글 하나를 올리고 결과를 돌려줍니다. as_draft=True 면 공개하지 않고 임시저장합니다."""

    def update(self, *, post_id: str, title: str, html: str, labels: list[str]) -> PublishResult:
        """이미 올린 글의 제목·본문·라벨을 고칩니다. 임시저장/공개 상태는 그대로 둡니다."""
        raise NotImplementedError
