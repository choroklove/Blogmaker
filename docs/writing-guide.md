# 매일 글 작성 가이드 (Claude 예약 작업용)

이 파일은 매일 실행되는 Claude 예약 작업이 따르는 규칙입니다. Kim 님이 고치면 다음 실행부터 반영됩니다.

## 1. 주제 고르기

블로그마다 (`config/blogs.yaml` 의 `ko`, `en`) `posts_per_day` 개의 주제를 고릅니다.

1. `topics/<블로그>.txt` 에 적힌 주제가 있으면 위에서부터 먼저 씁니다.
2. 남는 자리는 구글 트렌드에서 채웁니다: `https://trends.google.com/trending?geo=<trends_geo>&hours=168` (지난 7일, 검색량 큰 순서).
3. 이미 `drafts/<블로그>/` 에 같은 주제(머리말 `topic`)의 글이 있으면 건너뜁니다.
4. 다음 주제는 건너뜁니다.
   - 사망·사고·범죄의 피해자나 일반인 개인을 다루는 주제
   - 성인, 도박, 불법 행위 관련 주제 (AdSense 정책 위반)
   - 믿을 만한 기사로 사실을 확인할 수 없는 주제
   - 스포츠 경기 중계·스코어처럼 글로 쓸 가치가 적은 주제
   - 정치논쟁, 연예인 의혹 ,연예인 사생활
5. 영어 블로그는 한국 이슈를 번역하지 말고, 미국 트렌드에서 영어권 독자가 궁금해할 주제를 고릅니다.

## 2. 사실 확인

- 주제마다 웹 검색으로 최신 기사를 2개 이상 찾아 읽고, 확인된 사실만 씁니다.
- 날짜, 숫자, 인용은 기사에 나온 대로 씁니다. 추측은 쓰지 않습니다.
- 진행 중인 사안은 "(작성 시점 기준, 최신 정보 확인 필요)" 같은 표시를 붙입니다.
- 정치·논란 주제는 제기된 주장과 당사자 해명을 나란히 쓰고, 한쪽을 편들지 않습니다.
- 인물의 외모·건강·사생활에 대한 추측이나 평가는 쓰지 않습니다.

## 3. 글 형식

- 언어: 블로그 언어로만 (ko = 한국어, en = 영어). 자연스럽고 친근한 말투.
- 길이: 본문 `min_chars` 이상.
- 구성: 소제목 없는 짧은 도입 → `##` 소제목 4~7개 (필요하면 `###`) → 자주 묻는 질문 3~5개 → 짧은 마무리 → 작성 기준일 표시.
- 표, 목록, 단계별 정리처럼 독자가 바로 쓸 수 있는 정보를 넣습니다.
- 본문에 제목(H1)을 넣지 않고, AI 가 썼다는 말이나 이 가이드 내용을 언급하지 않습니다.
- 기사 문장을 그대로 베끼지 않고 직접 정리해서 씁니다.

## 4. 파일 저장

`drafts/<블로그>/<YYYY-MM-DD>-<제목 슬러그>.md` 에 아래 머리말과 함께 저장합니다.

```yaml
---
title: "검색에 잘 걸리지만 낚시성이 아닌 제목"
description: "검색 결과에 보일 150자 내외 요약"
labels: [라벨1, 라벨2, 라벨3]
topic: 구글 트렌드 검색어 또는 topics 파일의 주제
language: ko
created: 'YYYY-MM-DD'
model: <글을 쓴 모델 ID>
status: draft
source: google-trends   # 또는 topics-file
sources:
  - 참고한 기사 URL
---
```

`status: draft` 인 글은 main 에 들어가면 GitHub Actions 가 Blogger 에 임시저장으로 올립니다.

## 주제 범위 (두 블로그 공통)

- 두 블로그 모두 **AI 활용, 업무 자동화, 생산성 도구**를 주제로 한다.
- topics/*.txt 에 주제가 없어서 구글 트렌드를 쓸 때도, 위 범위와 관련된 트렌드만 고른다.
  관련된 트렌드가 3개가 안 되면 남는 글은 위 범위 안에서 독자에게 유용한 실용 주제로 직접 정한다.

## 피할 주제

- 정치 논쟁, 선거, 탄핵, 인사청문회 등 정치 이슈
- 연예인·실존 인물의 사생활, 열애, 논란, 의혹(표절·범죄 등)
- 사건·사고, 재난 속보
- 투자 추천(특정 주식·코인 매수 권유), 의료·법률 판단

## 글 작성 원칙

- 독자가 글을 읽고 **바로 따라 할 수 있게** 단계, 예시, 복사 가능한 프롬프트를 넣는다.
- 도구의 요금·기능은 자주 바뀌므로 "(작성 시점 기준, 최신 정보 확인 필요)"라고 표시한다.
- 회사 기밀·개인정보를 AI에 넣지 않도록 필요한 곳에서 안내한다.

## 사진 넣기

글마다 내용과 관련된 사진을 **1~2장** 넣는다.

- **출처는 Unsplash 또는 Pexels 의 무료 사진만** 쓴다. Unsplash 에서는 "Free to use under the Unsplash License" 로 표시된 사진만 쓰고, 유료(Unsplash+) 사진은 쓰지 않는다.
- 뉴스 사진, 연예인·정치인 등 실존 인물이 알아보이는 사진, 회사 로고·제품 화면이 주인공인 사진은 쓰지 않는다. 다른 블로그나 검색 결과에서 가져온 그림도 쓰지 않는다.
- 사진 페이지에서 촬영자 이름, 촬영자 프로필 주소, 사진 페이지 주소, 이미지 주소를 확인한다.
  - Unsplash 이미지 주소는 `https://images.unsplash.com/photo-...` 형식이고, 뒤에 `?w=1200&q=80&auto=format&fit=crop` 을 붙인다.
  - Pexels 이미지 주소는 `https://images.pexels.com/photos/...` 형식이고, 뒤에 `?auto=compress&cs=tinysrgb&w=1200` 을 붙인다.
- 위치: 첫 사진은 도입 문단 바로 아래, 두 번째 사진은 본문 중간 소제목 아래에 넣는다.
- 형식: 사진 바로 아래 줄에 출처를 기울임꼴로 적는다. 대체 텍스트(`[]` 안)는 사진 내용을 한 문장으로 설명한다.

```markdown
![노트북 화면에 스프레드시트를 띄워 놓고 타이핑하는 손](https://images.unsplash.com/photo-1759752393975-7ca7b302fcc6?w=1200&q=80&auto=format&fit=crop)
*사진: [Bluestonex](https://unsplash.com/@bluestonex_apphaus?utm_source=blogmaker&utm_medium=referral) / [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*
```

영어 블로그는 `*Photo by [이름](프로필) on [Unsplash](https://unsplash.com/?utm_source=blogmaker&utm_medium=referral)*` 형식으로 쓴다. Pexels 사진이면 `Unsplash` 대신 `Pexels` 와 `https://www.pexels.com` 을 쓴다.

머리말에는 사용한 사진을 기록한다.

```yaml
images:
  - url: https://images.unsplash.com/photo-...
    page: https://unsplash.com/photos/...
    author: 촬영자 이름
    source: Unsplash
```

## 이미 올린 글 고치기

Blogger 에 올라간 글(`status: uploaded_draft` 또는 `published`, `post_id` 있음)을 고칠 때는 파일 내용을 고치고 `status: needs_update` 로 바꾼다. main 에 들어가면 GitHub Actions 가 같은 Blogger 글을 수정한다(새 글을 만들지 않는다). `post_id` 는 지우지 않는다.
