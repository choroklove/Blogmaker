from scripts.publishers.base import Publisher, PublishResult


def get_publisher(cfg: dict) -> Publisher:
    """config/blogs.yaml 의 platform 값(기본 blogger)에 맞는 발행기를 돌려줍니다."""
    platform = cfg.get("platform", "blogger")
    if platform == "blogger":
        from scripts.publishers.blogger import BloggerPublisher

        return BloggerPublisher.from_config(cfg)
    # 나중에 WordPress 추가 예: scripts/publishers/wordpress.py 에 WordPressPublisher 구현 후 여기 연결
    raise SystemExit(f"지원하지 않는 platform: {platform}")


__all__ = ["Publisher", "PublishResult", "get_publisher"]
