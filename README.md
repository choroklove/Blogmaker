# Blogmaker

Claude 구독만으로 블로그 글을 매일 쓰고, Google Blogger 에 자동으로 올리는 도구입니다.
한국어 블로그와 영어 블로그 두 개를 운영하고, AdSense 로 수익화하는 것을 목표로 합니다.
**Claude API 키는 필요 없습니다.**

- **글 작성**: Claude 프로젝트의 매일 예약 작업 (오전 8시 43분, 한국 시간)
  구글 트렌드 확인 → 주제 목록을 구글 드라이브에 저장 → 사실 확인 후 글 작성 → GitHub PR 로 올림
- **발행**: PR 을 병합(merge)하면 GitHub Actions 가 Blogger 에 **임시저장**으로 올림
- **검토**: Blogger 관리 화면에서 읽고 직접 **게시**
- **이전 대비**: 발행 부분이 분리되어 있어, 나중에 WordPress 로 옮길 때 `scripts/publishers/` 에 발행기만 추가하면 됩니다.

## 폴더 구조

```
docs/writing-guide.md  매일 예약 작업이 따르는 글쓰기 규칙 (고치면 다음 날부터 반영)
config/blogs.yaml      블로그별 설정 (구글 트렌드 국가, 하루 글 수, 최소 글자 수, 블로그 ID 시크릿 이름)
topics/ko.txt, en.txt  (선택) 직접 쓰고 싶은 주제. 트렌드보다 먼저 씀
drafts/ko, en/         작성된 글 (Markdown + 머리말). 업로드 상태도 여기에 기록
scripts/
  publish.py           초안 → Blogger 업로드
  publishers/          발행 플랫폼 (현재 blogger.py)
  get_refresh_token.py Google 인증 토큰을 받는 1회용 도우미
.github/workflows/publish.yml   main 에 글이 들어오면 Blogger 업로드
```

## 동작 흐름

1. 매일 아침 Claude 예약 작업이 실행됩니다.
2. 구글 트렌드(한국 블로그는 대한민국, 영어 블로그는 미국, 지난 7일)에서 글로 쓸 만한 주제를 블로그마다 3개 고릅니다. `topics/*.txt` 에 적어 둔 주제가 있으면 그것부터 씁니다.
3. 고른 주제와 선정 이유를 구글 드라이브 문서로 저장합니다.
4. 주제마다 기사로 사실을 확인한 뒤 글을 써서 `drafts/` 에 넣고, GitHub 에 PR 을 엽니다.
5. Kim 님이 PR 을 병합하면 GitHub Actions 가 `status: draft` 글을 Blogger 에 **임시저장**으로 올리고, 상태를 `uploaded_draft` 로 바꿉니다.
   한 번에 블로그마다 1편씩 올리고, 나머지는 한국 시간 오전 10시·오후 2시·6시·10시 예약 실행에 나눠 올립니다.
   3번 실패한 글은 `status: upload_failed` 로 바뀌고 더 시도하지 않습니다(머리말 `upload_error` 에 이유가 적힙니다). 다시 시도하려면 `status: draft` 로 되돌리고 `upload_attempts` 줄을 지우세요.
6. Blogger 관리 화면에서 글을 읽고, 필요하면 고친 뒤 **게시**를 누릅니다.

---

## 처음 설정하기 (직접 해야 하는 부분)

아래 순서대로 한 번만 해 두면 됩니다. 비밀 값은 모두 GitHub Secrets 에만 넣고, 파일로 커밋하지 마세요.

### 1단계. Blogger 블로그 두 개 만들기

1. https://www.blogger.com 에 블로그를 운영할 Google 계정으로 로그인합니다.
2. **새 블로그 만들기** → 이름과 주소(예: `내블로그이름.blogspot.com`)를 정합니다. 한국어용 하나, 영어용 하나를 만듭니다.
3. 각 블로그의 **설정 → 기본 → 언어**를 각각 한국어 / English 로 맞춥니다.
4. **블로그 ID 확인**: 블로그 관리 화면 주소창을 보면 `https://www.blogger.com/blog/posts/1234567890123456789` 처럼 숫자가 있습니다. 이 숫자가 블로그 ID 입니다. 두 블로그 모두 적어 두세요.

### 2단계. Google Cloud 에서 OAuth 클라이언트 만들기

1. https://console.cloud.google.com 에 같은 Google 계정으로 로그인하고, 상단에서 **새 프로젝트**를 만듭니다 (예: `blogmaker`).
2. **API 및 서비스 → 라이브러리**에서 `Blogger API v3` 를 검색해 **사용 설정**을 누릅니다.
3. **API 및 서비스 → OAuth 동의 화면** (또는 *Google 인증 플랫폼*):
   - 사용자 유형: **외부(External)**
   - 앱 이름, 지원 이메일, 개발자 연락처에 내 정보를 넣고 저장합니다.
   - **대상(Audience) → 테스트 사용자**에 내 Gmail 주소를 추가합니다.
   - ⚠️ 중요: 설정이 끝나면 **앱 게시(Publish app) → 프로덕션으로 전환**을 눌러 주세요.
     *테스트* 상태로 두면 리프레시 토큰이 **7일 뒤 만료**되어 자동 업로드가 멈춥니다.
     개인용이라 Google 검수는 받지 않아도 되고, 로그인할 때 "확인되지 않은 앱" 경고가 뜨면 **고급 → (앱 이름)(으)로 이동**을 누르면 됩니다.
4. **API 및 서비스 → 사용자 인증 정보 → 사용자 인증 정보 만들기 → OAuth 클라이언트 ID**
   - 애플리케이션 유형: **데스크톱 앱**
   - 만든 뒤 **JSON 다운로드**를 눌러 `client_secret_....json` 파일을 받습니다.

### 3단계. 리프레시 토큰 받기 (내 PC 에서 1회)

Python 3.10 이상이 설치된 PC 에서 저장소를 내려받은 폴더로 이동한 뒤:

```bash
pip install google-auth-oauthlib
python scripts/get_refresh_token.py ~/Downloads/client_secret_xxxx.json
```

브라우저가 열리면 블로그 주인 계정으로 로그인 → 허용. 터미널에 아래 세 값이 출력됩니다.

```
GOOGLE_CLIENT_ID      = ...
GOOGLE_CLIENT_SECRET  = ...
GOOGLE_REFRESH_TOKEN  = ...
```

`client_secret_*.json` 파일은 `.gitignore` 에 들어 있어 커밋되지 않지만, 저장소 폴더 밖에 보관하는 것을 권장합니다.

### 4단계. GitHub Secrets 등록

GitHub 저장소 → **Settings → Secrets and variables → Actions → New repository secret** 에서 아래 5개를 등록합니다.

| 이름 | 값 |
|---|---|
| `GOOGLE_CLIENT_ID` | 3단계 출력값 |
| `GOOGLE_CLIENT_SECRET` | 3단계 출력값 |
| `GOOGLE_REFRESH_TOKEN` | 3단계 출력값 |
| `BLOGGER_BLOG_ID_KO` | 1단계의 한국어 블로그 ID |
| `BLOGGER_BLOG_ID_EN` | 1단계의 영어 블로그 ID |

시크릿이 아직 없으면 워크플로는 실패하지 않고 업로드만 건너뜁니다. 글은 `drafts/` 에 계속 쌓이고, 설정을 마친 뒤 한 번에 올라갑니다.

### 5단계. 첫 업로드 확인

1. GitHub 저장소 → **Actions → Blogger 업로드 → Run workflow** 를 누릅니다.
2. 끝나면 Blogger 관리 화면의 **글 목록**에 *임시저장* 글이 생겼는지 확인합니다.

---

### (선택) API 가 막힐 때: 이메일로 게시

Blogger API 가 새 글 만들기를 `403 PERMISSION_DENIED` 로 거절하면, 아래 값이 있을 때 자동으로 Blogger 의 '이메일로 게시'(Mail2Blogger) 로 대신 보냅니다.

1. Blogger → 블로그 선택 → **설정 → 이메일 → 이메일을 사용하여 게시**에서 비밀 주소를 만들고, **이메일을 임시 저장 게시물로 저장**을 고릅니다. 한국어·영어 블로그 각각 합니다.
2. 메일을 보낼 Gmail 계정에서 2단계 인증을 켜고 **앱 비밀번호**를 만듭니다 (Google 계정 → 보안 → 앱 비밀번호).
3. GitHub Secrets 에 4개를 추가합니다: `SMTP_USER`(Gmail 주소), `SMTP_PASSWORD`(앱 비밀번호), `MAIL2BLOGGER_KO`, `MAIL2BLOGGER_EN`(1번의 비밀 주소).

메일로 보낸 글은 `status: emailed` 로 기록되고 다시 보내지 않습니다. 글 ID 를 알 수 없고 **라벨이 붙지 않습니다**. 대신 글마다 `SMTP_USER` 주소로 "[Blogmaker 라벨] 제목" 메일이 가고, Actions 실행 요약 화면에도 표로 나옵니다. 그 줄을 복사해 Blogger 의 라벨 칸에 붙여 넣으세요. 비밀 주소를 아는 사람은 누구나 글을 올릴 수 있으니 외부에 알리지 마세요.

## 매일 할 일

1. 아침에 Claude 가 연 PR 과 구글 드라이브의 주제 목록을 훑어보고, 괜찮으면 PR 을 **병합**합니다. 빼고 싶은 글은 PR 에서 해당 파일을 지우면 됩니다.
2. Blogger 에서 임시저장된 글을 읽고 사실관계(숫자, 가격, 제도 등)를 확인합니다.
   글 안에 "(작성 시점 기준, 최신 정보 확인 필요)" 같은 표시가 있으면 꼭 확인하세요.
3. 내 경험이나 사진, 의견을 한두 문단이라도 덧붙이면 품질과 검색 노출 모두에 도움이 됩니다.
4. **게시**를 누릅니다.

### 바로 공개로 바꾸고 싶다면

검토 없이 자동 공개는 AdSense 승인과 검색 품질 측면에서 위험이 크니, 글 품질에 확신이 생긴 뒤에 켜는 것을 권장합니다.
켜려면 **Settings → Secrets and variables → Actions → Variables** 에 `PUBLISH_MODE` = `live` 를 추가하세요.
한 번만 공개로 올리고 싶으면 수동 실행(Run workflow) 시 `publish_mode` 를 `live` 로 고르면 됩니다.

## 설정 바꾸기

| 하고 싶은 것 | 방법 |
|---|---|
| 하루에 쓰는 글 수 | `config/blogs.yaml` 의 `posts_per_day` |
| 주제를 가져올 나라 | `config/blogs.yaml` 의 `trends_geo` (예: KR, US, GB) |
| 글 길이 기준, 독자층 | `config/blogs.yaml` 의 `min_chars`, `audience` |
| 글 쓰는 규칙, 피할 주제 | `docs/writing-guide.md` |
| 직접 원하는 주제 | `topics/*.txt` 에 `주제 \| 추가 지시` 형식으로 작성 |
| 한쪽 블로그만 업로드 | 저장소 변수 `BLOGS` = `ko` 또는 `en` |
| 작성 시간 변경·일시 정지 | Claude 프로젝트 채팅에서 "예약 작업 시간을 바꿔 줘"처럼 요청 |
| 다시 써야 하는 글 | 해당 `drafts/` 파일을 지우고 `topics/*.txt` 에 주제를 적으면 다음 날 새로 씁니다 |

## 내 PC 에서 업로드 확인하기 (선택)

```bash
pip install -r requirements.txt
python -m scripts.publish --blog ko --dry-run   # 올릴 대상만 확인
```

업로드까지 하려면 4단계의 값을 같은 이름의 환경 변수로 설정한 뒤 `python -m scripts.publish --blog ko` 를 실행합니다.

## AdSense 신청 팁

- Blogger 관리 화면의 **수입(Earnings)** 메뉴에서 AdSense 를 연결할 수 있습니다.
- 신청 전에 블로그마다 **양질의 글을 충분히(보통 15~30편 이상)** 쌓고, **소개(About), 연락처, 개인정보처리방침** 페이지를 만들어 두는 것이 좋습니다.
- Google 은 사람에게 도움이 되지 않는 대량 자동 생성 글을 스팸 정책 위반으로 봅니다. 그래서 이 도구는 기본값을 *임시저장 → 사람 검토 → 게시*로 두었습니다. 글마다 직접 확인하고 내 관점을 더하는 것이 승인과 장기 수익에 가장 중요합니다.

## 문제 해결

- **`Google 토큰 갱신 실패 (400) invalid_grant`**: 리프레시 토큰이 만료되었거나 취소되었습니다. OAuth 동의 화면이 *프로덕션*인지 확인한 뒤 4단계를 다시 하고 `GOOGLE_REFRESH_TOKEN` 시크릿을 새 값으로 바꾸세요.
- **`Blogger 업로드 실패 (403)`**: Blogger API v3 가 사용 설정되어 있는지, 토큰을 받은 계정이 그 블로그의 관리자인지 확인하세요.
- **`Blogger 업로드 실패 (404)`**: `BLOGGER_BLOG_ID_KO` / `_EN` 값이 올바른지 확인하세요.
- **아침에 PR 이 안 올라왔어요**: Claude 프로젝트에서 예약 작업 실행 기록을 확인해 달라고 요청하세요. Claude 구독 사용량 한도에 걸리면 그날 실행이 실패할 수 있습니다.

## 나중에 WordPress 로 옮기기

`scripts/publishers/base.py` 의 `Publisher` 인터페이스(`publish(title, html, labels, as_draft)`)를 구현한
`scripts/publishers/wordpress.py` 를 추가하고, `scripts/publishers/__init__.py` 에 연결한 다음
`config/blogs.yaml` 의 블로그 설정에 `platform: wordpress` 를 넣으면 됩니다. 글 작성 부분은 그대로 씁니다.
