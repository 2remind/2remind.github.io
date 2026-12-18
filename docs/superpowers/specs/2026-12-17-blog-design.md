# 2remind 블로그 설계서

작성일: 2026-12-17

## 의도

개발한 프로그램을 한 화면에서 둥근 상자로 보여 주고, 상자를 누르면 설명 페이지로 들어가는 개인 블로그. 프로그램 상자는 사용자가 필요할 때 직접 추가한다. 글쓰기 기능은 우선 만들지 않고 나중에 추가한다(2026-12-17 사용자 결정: '글' 상자 제외).

## 목표 / 비목표

목표
- 주소 `https://2remind.github.io` (GitHub Pages, 저장소 `2remind/2remind.github.io`)
- 첫 화면: 왼쪽 위 `2remind`, 그 아래 링크 아이콘 상자, 오른쪽에 모서리가 둥근 상자들
- 상자를 누르면 다른 페이지로 이동

비목표
- 글쓰기(글 목록·글 페이지·'글' 상자) — 나중에 추가. 그때 Jekyll `_posts`를 쓰면 지금 구조를 바꾸지 않고 넣을 수 있다
- 댓글, 방문 통계, 검색, 태그, RSS, 다국어, 사용자 지정 도메인

하지 말아야 할 것
- 상자나 링크 하나를 추가하려고 HTML이나 CSS를 고쳐야 하는 구조
- 외부 글꼴·스크립트·CDN에 의존
- 상자 제목이 단어 중간이나 가운뎃점(`·`) 앞에서 끊기는 것

## 접근 방식 (검토 결과)

| 방식 | 장점 | 단점 |
|---|---|---|
| **Jekyll (선택)** | GitHub Pages가 직접 빌드, PC에 도구 설치 불필요 | 기능이 단순, 로컬 미리보기에는 Ruby 필요 |
| Astro | 확장이 자유롭고 미리보기가 빠름 | Node.js·Actions 설정과 업데이트 관리 필요 |
| 순수 HTML+JS | 가장 단순 | 글 목록 수작업, 검색 노출 약함 |

사용자가 Jekyll을 골랐다. 플러그인은 GitHub Pages 기본 제공분 외에는 쓰지 않는다.

## 확정한 디자인

사용자가 브라우저 미리보기로 확인하고 확정했다. 미리보기 원본: [`2026-12-17-blog-mockup/index.html`](2026-12-17-blog-mockup/index.html) — 색·크기·간격은 이 파일의 CSS를 그대로 따른다. (미리보기는 한 파일에서 `#주소`로 화면을 바꾸지만, 실제 블로그는 페이지마다 별도 주소를 가진다.)

```
╭──────────────╮ ╭──────────────╮ ╭──────────────╮ ╭──────────────╮
│ 2remind      │ │ [아이콘]     │ │ [아이콘]     │ │ [아이콘]     │
╰──────────────╯ │              │ │              │ │              │
╭──────────────╮ │ 지방공무원   │ │ K-에듀파인   │ │ K-에듀파인   │
│ (GitHub)     │ │ 인사발령 도우미│ │ 과제카드·…  │ │ 문서 수신 …  │
╰──────────────╯ ╰──────────────╯ ╰──────────────╯ ╰──────────────╯
```

**왼쪽 열 (너비 305px, 스크롤해도 고정)**
- `2remind` 상자: 글자만(높이 104px). 아래 문구 없음. 누르면 첫 화면.
- 링크 상자(높이 104px, `2remind` 상자와 같은 크기): 제목 글자 없이 **대표 아이콘만** 가로로 나열(40px 버튼, 아이콘 24px). 마우스를 올리면 이름이 뜨고(`title`), 화면 낭독기용 `aria-label`을 단다. 새 탭으로 연다.

**오른쪽 상자**
- 크기는 **왼쪽 상자 두 개를 합친 크기**: 너비 305px, 높이 228px(104 + 간격 20 + 104). 상자 사이 간격 20px.
- 내용은 **아이콘(64px, 둥근 모서리)과 제목뿐**이다. 설명·배포처 표시 없음.
- **왼쪽 정렬**: 아이콘 아래에 제목, 둘 다 왼쪽 맞춤. 세로로는 상자 가운데.
- 제목 줄바꿈은 프로그램 파일에 적은 **줄 단위(`card_title`)** 사이에서만 일어난다. 각 단위 안에서는 줄을 바꾸지 않는다(`white-space: nowrap`). 305px에서는 지금 세 제목이 모두 한 줄에 들어가고, 좁은 화면이나 긴 제목에서만 단위 사이로 줄이 바뀐다.
- 순서: 프로그램(`order` 순).
- 마우스를 올리거나 키보드로 고르면 살짝 떠오른다. 상자 전체가 `<a>`.
- 페이지 최대 너비 1328px: 넓은 화면에서 **한 행에 상자 4개**(왼쪽 열 + 프로그램 상자 3개). 넘치면 다음 줄로.

**프로그램 페이지**: ← 처음으로 / 아이콘 + 제목 / 스토어 버튼(글자 버튼) / 대표 사진 / 본문(사용자가 직접 마크다운으로 작성). 한 줄 소개는 없다(2026-12-18 사용자 결정). 지금 프로그램은 `cbe_pa_summary` 하나이고 나머지 둘은 삭제했다. 앞으로 추가하는 프로그램도 같은 형식을 따른다.

**좁은 화면(640px 미만)**: 왼쪽 열이 위로 올라가고, 상자는 두 줄씩(높이 자동, 최소 170px).

**어두운 화면**: 시스템 설정이 어두우면 미리보기의 어두운 색 변수로 바뀐다.

## 구성

| 파일 | 역할 |
|---|---|
| `_config.yml` | 사이트 설정, `programs` 컬렉션(`output: true`, 주소 `/programs/<이름>/`), `docs/`·`AGENTS.md`·`README.md`를 게시에서 제외 |
| `index.html` | 첫 화면 |
| `_layouts/default.html` | 공통 틀(왼쪽 열 포함) |
| `_layouts/program.html` | 프로그램 페이지 |
| `_data/links.yml` | 링크 아이콘 목록 |
| `_includes/icons/<이름>.svg` | 링크 아이콘 SVG |
| `_programs/<영문이름>.md` | 파일 하나 = 상자 하나 |
| `assets/css/style.css` | 직접 작성한 스타일(미리보기 CSS 기반) |
| `assets/programs/<영문이름>/icon.png`, `screenshot.png` | 프로그램 아이콘(128px)·화면 그림 |
| `README.md` | 상자·링크 추가 방법 |

`_programs/<영문이름>.md` 앞머리

```yaml
title: 충북교육청 지방공무원 인사발령 도우미   # 프로그램 페이지 제목
card_title: [지방공무원, 인사발령 도우미]      # 상자 제목, 이 단위 사이에서만 줄바꿈
order: 1
icon: /assets/programs/cbe_pa_summary/icon.png
store_name: Microsoft Store                  # 버튼 글자: "<store_name>에서 받기"
store_url: https://apps.microsoft.com/detail/9PCGT3VPXF5J
screenshot: /assets/programs/cbe_pa_summary/screenshot.png   # 선택
release_url:   # 선택, 처음에는 비움
source_url:    # 선택, 처음에는 비움
```

본문은 사용법·고지(마크다운). 선택 항목이 없으면 그 버튼·그림을 그리지 않는다. `card_title`이 없으면 `title`을 한 덩어리로 쓴다(`word-break: keep-all`).

`_data/links.yml`

```yaml
- name: GitHub
  url: https://github.com/2remind
  icon: github        # _includes/icons/github.svg
```

## 처음 넣는 내용

| 순서 | `card_title` | 스토어 링크 | 출처 (`C:\Dev\…`) | 비고 |
|---|---|---|---|---|
| 1 | 지방공무원 / 인사발령 도우미 | `https://apps.microsoft.com/detail/9PCGT3VPXF5J` | `cbe_pa_summary` | 게시 확인됨 |
| 2 | K-에듀파인 / 과제카드·수신처 도우미 | `https://apps.microsoft.com/detail/9NTJG99ZLRJV` | `edufine_helper` | 2026-12-17 기준 인증 중(페이지 404). 게시되면 열린다 |
| 3 | K-에듀파인 / 문서 수신 알리미 | `https://chromewebstore.google.com/detail/ehehaianednonehbmbjhnjgjjlcipjbh` | `edufine_notifier` | Chrome 웹 스토어, Chrome·Edge용 |

- 아이콘·그림은 미리보기 폴더(`2026-12-17-blog-mockup/img/`)에 이미 뽑아 둔 것을 쓴다: `pa-icon.png`(`cbe_pa_summary.ico`의 256px), `helper-icon.png`(`images/icon.png`), `notifier-icon.png`(`images/store-logo.png`), 화면 그림은 각 저장소 `images/screenshot.png`. 아이콘은 128px로 맞춘다.
- 소개·사용법은 각 `README.md`의 사용자용 부분만 짧게 옮긴다(미리보기 문구 참고). README에 없는 기능을 지어내지 않고, "개인이 만든 비공식 프로그램" 고지를 유지한다. 비공개 저장소의 내부 문서는 옮기지 않는다.
- 버튼은 스토어 하나만. 배포가 스토어 전용이고, 알리미·과제카드 도우미의 소스 저장소는 비공개이기 때문이다.
- 링크: GitHub 하나.

## 제약

- 저장소는 공개여야 한다(무료 GitHub Pages). 설계서·미리보기를 포함한 모든 파일이 공개된다. **저장소 생성과 첫 push 전에 올라갈 내용을 보여 주고 승인받는다.**
- 이메일·실명 등 개인정보는 넣지 않는다. 커밋 이메일은 GitHub 비공개용 주소.
- 라이선스: 외부 테마·글꼴·스크립트는 쓰지 않는다. GitHub 아이콘은 Simple Icons의 SVG 경로(CC0, 고지 의무 없음)를 쓰고, `README.md`에 출처를 한 줄 적는다. 스토어는 공식 배지 대신 글자 버튼을 쓴다.
- 기본 구조를 만든 직후 `/oh-my-claudecode:deepinit`으로 `AGENTS.md`를 만든다(게시 제외).

## 구현자에게 맡기는 것

미리보기에 없는 세부는 미리보기 CSS의 기존 값과 어울리게 정한다.

## 점검

- push 후 GitHub Pages 빌드 성공 확인.
- 브라우저로 첫 화면이 미리보기와 같은지, 상자 이동, 링크 아이콘, 좁은 화면(375px), 제목 줄바꿈 위치를 확인.
