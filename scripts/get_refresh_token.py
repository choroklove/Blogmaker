"""내 PC 에서 한 번만 실행해 Google 리프레시 토큰을 받는 도우미.

준비: Google Cloud 콘솔에서 'OAuth 클라이언트 ID (데스크톱 앱)' 을 만들고 JSON 을 내려받으세요.
실행:
    pip install google-auth-oauthlib
    python scripts/get_refresh_token.py client_secret_xxx.json

브라우저가 열리면 블로그를 소유한 Google 계정으로 로그인하고 허용을 누르세요.
출력된 값 3개를 GitHub Secrets 에 등록합니다. JSON 파일과 출력값은 절대 저장소에 커밋하지 마세요.
"""
import sys

from google_auth_oauthlib.flow import InstalledAppFlow

SCOPES = ["https://www.googleapis.com/auth/blogger"]


def main() -> None:
    if len(sys.argv) != 2:
        raise SystemExit("사용법: python scripts/get_refresh_token.py <client_secret.json 경로>")
    flow = InstalledAppFlow.from_client_secrets_file(sys.argv[1], SCOPES)
    creds = flow.run_local_server(port=0, access_type="offline", prompt="consent")
    print("\n아래 값을 GitHub Secrets 에 등록하세요:\n")
    print(f"GOOGLE_CLIENT_ID      = {creds.client_id}")
    print(f"GOOGLE_CLIENT_SECRET  = {creds.client_secret}")
    print(f"GOOGLE_REFRESH_TOKEN  = {creds.refresh_token}")


if __name__ == "__main__":
    main()
