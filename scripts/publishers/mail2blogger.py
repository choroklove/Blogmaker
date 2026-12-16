"""Blogger '이메일로 게시'(Mail2Blogger) 로 글을 보내는 예비 경로.

Blogger API 가 새 글 만들기를 403 으로 막을 때 씁니다. Blogger 설정 → 이메일 → '이메일을 사용하여 게시' 의
비밀 주소로 HTML 메일을 보내면, Blogger 가 그 메일을 글로 만듭니다.
- Blogger 설정에서 '이메일을 임시 저장 게시물로 저장'을 골라 두면 임시저장으로 들어갑니다.
- 메일로 만든 글은 글 ID 를 알 수 없고 라벨도 붙지 않습니다. 라벨은 Blogger 에서 직접 붙여 주세요.

필요한 환경 변수 (GitHub Secrets):
    SMTP_USER       보내는 Gmail 주소
    SMTP_PASSWORD   그 계정의 '앱 비밀번호' (일반 비밀번호 아님)
    config/blogs.yaml 의 mail_to_env 가 가리키는 변수 (예: MAIL2BLOGGER_KO) 에 Blogger 비밀 주소
"""
from __future__ import annotations

import os
import smtplib
from email.message import EmailMessage

SMTP_HOST = os.environ.get("SMTP_HOST", "smtp.gmail.com")
SMTP_PORT = int(os.environ.get("SMTP_PORT", "465"))


def mail_target(cfg: dict) -> str:
    """이 블로그의 Blogger 비밀 주소. 설정이 없으면 빈 문자열."""
    env = cfg.get("mail_to_env", "")
    return os.environ.get(env, "").strip() if env else ""


def is_configured(cfg: dict) -> bool:
    return bool(mail_target(cfg) and os.environ.get("SMTP_USER") and os.environ.get("SMTP_PASSWORD"))


def _send(msg: EmailMessage) -> None:
    with smtplib.SMTP_SSL(SMTP_HOST, SMTP_PORT, timeout=60) as smtp:
        smtp.login(os.environ["SMTP_USER"].strip(), os.environ["SMTP_PASSWORD"].strip())
        smtp.send_message(msg)


def send_post(cfg: dict, *, title: str, html: str) -> None:
    user = os.environ["SMTP_USER"].strip()
    msg = EmailMessage()
    msg["Subject"] = title
    msg["From"] = user
    msg["To"] = mail_target(cfg)
    msg.set_content("이 메일은 HTML 로 작성되었습니다.")
    msg.add_alternative(html, subtype="html")
    try:
        _send(msg)
    except (smtplib.SMTPException, OSError) as exc:
        raise RuntimeError(f"이메일 게시 실패: {exc}") from exc


def label_line(labels: list[str]) -> str:
    """Blogger 라벨 입력란에 그대로 붙여 넣을 수 있는 한 줄 (쉼표로 구분)."""
    return ", ".join(str(label) for label in labels)


def send_label_note(cfg: dict, *, title: str, labels: list[str]) -> None:
    """메일로 만든 글에는 라벨이 안 붙으므로, 붙일 라벨을 SMTP_USER 본인에게 메일로 알려 줍니다.
    알림이 실패해도 글은 이미 보냈으니 경고만 남깁니다."""
    user = os.environ["SMTP_USER"].strip()
    msg = EmailMessage()
    msg["Subject"] = f"[Blogmaker 라벨] {title}"
    msg["From"] = user
    msg["To"] = user
    msg.set_content(
        f"Blogger 임시저장에 들어간 글: {title}\n"
        f"블로그: {cfg.get('language', '')}\n\n"
        "아래 줄을 복사해서 Blogger 글 편집 화면의 '라벨'에 붙여 넣으세요.\n\n"
        f"{label_line(labels)}\n"
    )
    try:
        _send(msg)
    except (smtplib.SMTPException, OSError) as exc:
        print(f"::warning::라벨 알림 메일을 보내지 못했습니다 ({title}): {exc}")
