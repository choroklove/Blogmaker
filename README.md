# Blogmaker

Claude 로 블로그 글 초안을 만들고, Google Blogger 에 자동으로 올리는 도구입니다.
한국어 블로그와 영어 블로그 두 개를 동시에 운영하고, AdSense 로 수익화하는 것을 목표로 합니다.

- **글 생성**: Claude API (`claude-opus-5-5`)
- **발행**: Blogger API v3 (기본값은 **임시저장**, 직접 검토 후 게시)
- **자동 실행**: GitHub Actions 로 매일 오전 9시(한국 시간)
- **이전 대비**: 발행 부분이 분리되어 있어, 나중에 WordPress 로 옮길 때 `scripts/publishers/` 에 발행기만 추가하면 됩니다.

## 폴더 구조

```
topics/            주제 목록 (ko.txt, en.txt) — 한 줄에 주제 하나
drafts/ko, en/     Claude 가 만든 글 (Markdown + 머리말). 업로드 상태도 여기에 기록
config/blogs.yaml  블로그별 설정 (언어, 최소 글자 수, 블로그 ID 시크릿 이름)
scripts/
  generate.py      주제 → 글 초안 생성
  publish.py       초안 → Blogger 업로드
  publishers/      발행 플랫폼 (현재 blogger.py)
  get_refresh_token.py  Google 인증 토큰을 받는 1회용 도우미
.github/workflows/auto-post.yml   매일 자동 실행
```

## 동작 흐름

1. `topics/ko.txt`, `topics/en.txt` 에서 아직 글이 없는 주제를 순서대로 고릅니다.
2. Claude 가 제목, 요약, 라벨, 본문을 작성해 `drafts/<언어>/날짜-제목.md` 로 저장합니다 (`status: draft`).
   본문이 `config/blogs.yaml` 의 `min_chars` 보다 짧으면 `status: needs_review` 로 저장되고 업로드되지 않습니다.
3. `status: draft` 인 글을 Blogger 에 **임시저장**으로 올리고, 상태를 `uploaded_draft` 로 바꿉니다.
4. 바뀐 초안 파일을 저장소에 자동 커밋합니다.
5. 여러분은 Blogger 관리 화면에서 글을 읽고, 필요하면 고친 뒤 **게시**를 누르면 됩니다.

---

## 처음 설정하기 (직접 해야 하는 부분)

아래 순서대로 한 번만 해 두면 됩니다. 비밀 값은 모두 GitHub Secrets 에만 넣고, 파일로 커밋하지 마세요.

### 1단계. Blogger 블로그 두 개 만들기

1. https://www.blogger.com 에 블로그를 운영할 Google 계정으로 로그인합니다.
2. **새 블로그 만들기** → 이름과 주소(예: `내블로그이름.blogspot.com`)를 정합니다. 한국어용 하나, 영어용 하나를 만듭니다.
3. 각 블로그의 **설정 → 기본 → 언어**를 각각 한국어 / English 로 맞춥니다.
4. **블로그 ID 확인**: 블로그 관리 화면 주소창을 보면 `https://www.blogger.com/blog/posts/1234567890123456789` 처럼 숫자가 있습니다. 이 숫자가 블로그 ID 입니다. 두 블로그 모두 적어 두세요.

### 2단계. Claude API 키 만들기

1. https://platform.claude.com 에 가입/로그인합니다 (claude.ai 와는 별도 계정입니다).
2. **Billing** 에서 결제 수단을 등록하고 크레딧을 충전합니다.
3. **API Keys → Create Key** 로 키를 만들고 복사합니다 (`sk-ant-...`). 이 화면을 닫으면 다시 볼 수 없습니다.

> 비용 감: 글 한 편(한국어 2,500자 / 영어 5,000자 이상)에 대략 수백 원 수준입니다. 실제 사용량은 콘솔의 Usage 화면에서 확인하세요.
> 비용을 줄이고 싶으면 저장소 변수 `CLAUDE_EFFORT` 를 `medium` 으로 낮출 수 있습니다 (아래 '설정 바꾸기' 참고).

### 3단계. Google Cloud 에서 OAuth 클라이언트 만들기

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

### 4단계. 리프레시 토큰 받기 (내 PC 에서 1회)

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

### 5단계. GitHub Secrets 등록

GitHub 저장소 → **Settings → Secrets and variables → Actions → New repository secret** 에서 아래 6개를 등록합니다.

| 이름 | 값 |
|---|---|
| `ANTHROPIC_API_KEY` | 2단계의 Claude API 키 |
| `GOOGLE_CLIENT_ID` | 4단계 출력값 |
| `GOOGLE_CLIENT_SECRET` | 4단계 출력값 |
| `GOOGLE_REFRESH_TOKEN` | 4단계 출력값 |
| `BLOGGER_BLOG_ID_KO` | 1단계의 한국어 블로그 ID |
| `BLOGGER_BLOG_ID_EN` | 1단계의 영어 블로그 ID |

시크릿이 아직 없으면 워크플로는 실패하지 않고 해당 단계를 건너뜁니다 (예: Claude 키만 넣으면 초안만 만들고 업로드는 건너뜀).

### 6단계. 첫 실행

1. `topics/ko.txt`, `topics/en.txt` 에 쓰고 싶은 주제를 한 줄씩 넣고 커밋합니다.
2. GitHub 저장소 → **Actions → 자동 글 생성 및 Blogger 업로드 → Run workflow** 를 누릅니다.
3. 끝나면 Blogger 관리 화면의 **글 목록**에 *임시저장* 글이 생겼는지 확인합니다.
4. 이후에는 매일 오전 9시에 블로그마다 1편씩 자동으로 만들어집니다.

---

## 매일 할 일

1. Blogger 에서 임시저장된 글을 읽고 사실관계(숫자, 가격, 제도 등)를 확인합니다.
   글 안에 "(작성 시점 기준, 최신 정보 확인 필요)" 같은 표시가 있으면 꼭 확인하세요.
2. 내 경험이나 사진, 의견을 한두 문단이라도 덧붙이면 품질과 검색 노출 모두에 도움이 됩니다.
3. **게시**를 누릅니다.

### 바로 공개로 바꾸고 싶다면

검토 없이 자동 공개는 AdSense 승인과 검색 품질 측면에서 위험이 크니, 글 품질에 확신이 생긴 뒤에 켜는 것을 권장합니다.
켜려면 **Settings → Secrets and variables → Actions → Variables** 에 `PUBLISH_MODE` = `live` 를 추가하세요.
한 번만 공개로 올리고 싶으면 수동 실행(Run workflow) 시 `publish_mode` 를 `live` 로 고르면 됩니다.

## 설정 바꾸기

| 하고 싶은 것 | 방법 |
|---|---|
| 하루에 올리는 글 수 | 저장소 변수 `POSTS_PER_RUN` (기본 1) |
| 한쪽 블로그만 운영 | 저장소 변수 `BLOGS` = `ko` 또는 `en` |
| 실행 시간 | `.github/workflows/auto-post.yml` 의 `cron` (UTC 기준, 한국 시간 −9시간) |
| 글 길이 기준, 독자층 | `config/blogs.yaml` 의 `min_chars`, `audience` |
| 글 쓰는 방식 | `scripts/generate.py` 의 `SYSTEM_PROMPT` |
| 모델 / 사고 깊이 | 저장소 변수 `CLAUDE_MODEL`(기본 `claude-opus-5-5`), `CLAUDE_EFFORT`(`low`/`medium`/`high`, 기본 `high`) |
| 특정 주제에 방향 주기 | `topics/*.txt` 에 `주제 \| 추가 지시` 형식으로 작성 |
| 다시 써야 하는 글 | 해당 `drafts/` 파일을 지우면 다음 실행 때 같은 주제로 새로 씁니다 |

## 내 PC 에서 직접 실행하기 (선택)

```bash
pip install -r requirements.txt
export ANTHROPIC_API_KEY=sk-ant-...
python -m scripts.generate --blog ko                  # 다음 주제 1편 생성
python -m scripts.generate --blog en --topic "원하는 주제"
python -m scripts.publish --blog ko --dry-run         # 올릴 대상만 확인
```

업로드까지 하려면 5단계의 Google 관련 값과 블로그 ID 를 같은 이름의 환경 변수로 설정한 뒤 `python -m scripts.publish --blog ko` 를 실행합니다.

## AdSense 신청 팁

- Blogger 관리 화면의 **수입(Earnings)** 메뉴에서 AdSense 를 연결할 수 있습니다.
- 신청 전에 블로그마다 **양질의 글을 충분히(보통 15~30편 이상)** 쌓고, **소개(About), 연락처, 개인정보처리방침** 페이지를 만들어 두는 것이 좋습니다.
- Google 은 사람에게 도움이 되지 않는 대량 자동 생성 글을 스팸 정책 위반으로 봅니다. 그래서 이 도구는 기본값을 *임시저장 → 사람 검토 → 게시*로 두었습니다. 글마다 직접 확인하고 내 관점을 더하는 것이 승인과 장기 수익에 가장 중요합니다.

## 문제 해결

- **`Google 토큰 갱신 실패 (400) invalid_grant`**: 리프레시 토큰이 만료되었거나 취소되었습니다. OAuth 동의 화면이 *프로덕션*인지 확인한 뒤 4단계를 다시 하고 `GOOGLE_REFRESH_TOKEN` 시크릿을 새 값으로 바꾸세요.
- **`Blogger 업로드 실패 (403)`**: Blogger API v3 가 사용 설정되어 있는지, 토큰을 받은 계정이 그 블로그의 관리자인지 확인하세요.
- **`Blogger 업로드 실패 (404)`**: `BLOGGER_BLOG_ID_KO` / `_EN` 값이 올바른지 확인하세요.
- **`남은 주제가 없습니다`**: `topics/*.txt` 에 새 주제를 추가하세요.

## 나중에 WordPress 로 옮기기

`scripts/publishers/base.py` 의 `Publisher` 인터페이스(`publish(title, html, labels, as_draft)`)를 구현한
`scripts/publishers/wordpress.py` 를 추가하고, `scripts/publishers/__init__.py` 에 연결한 다음
`config/blogs.yaml` 의 블로그 설정에 `platform: wordpress` 를 넣으면 됩니다. 글 생성 부분은 그대로 씁니다.
