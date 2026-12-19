# 2remind.github.io

**Generated:** 2026-12-18 · **Updated:** 2026-12-18

## Purpose
개발한 프로그램을 둥근 상자로 보여 주는 개인 블로그(Jekyll, GitHub Pages 기본 제공 기능만 사용). 주소 `https://2remind.github.io`. 설계서: `docs/superpowers/specs/2026-12-17-blog-design.md`.

## Key Files
| File | Description |
|------|-------------|
| `_config.yml` | 사이트 설정, `programs` 컬렉션(주소 `/programs/<이름>/`), 게시 제외 목록 |
| `index.html` | 첫 화면(프로그램 상자를 `order` 순으로 나열) |
| `_layouts/default.html` | 첫 화면 틀(왼쪽 `2remind`·링크 상자). `2remind` 상자는 `/profile/`로 이동 |
| `_layouts/bare.html` | 사이드바 없는 전체 폭 틀(프로그램·프로필 페이지). 맨 위 줄에 `← 처음으로`가 항상 있고 내용 상자는 그 아래에서 시작한다. 각 페이지에 `처음으로` 링크를 따로 넣지 않는다 |
| `_layouts/program.html` | 프로그램 페이지(`bare` 사용) |
| `profile.html` | 프로필 페이지(`/profile/`) |
| `assets/profile.jpg` | 프로필 사진(GitHub 프로필 사진, 320px) |
| `_includes/theme-init.html`, `_includes/theme-switch.html` | 화면 모드(시스템·라이트·다크) 선택. 선택은 브라우저 `localStorage`의 `theme`에 저장되고, 두 틀(`default`·`bare`)이 모두 포함한다 |
| `tools/preview.py` | Jekyll 없이 미리보기: `python tools/preview.py <출력폴더> 8765` 후 `http://localhost:8765/` (push 전에 항상 사용자에게 보여 준다) |
| `_data/links.yml` | 링크 아이콘 목록 |
| `_includes/icons/<이름>.svg` | 링크 아이콘 SVG |
| `_programs/<영문이름>.md` | 파일 하나 = 상자 하나(앞머리는 `README.md` 참고) |
| `assets/css/style.css` | 직접 작성한 스타일(미리보기 CSS 기반) |
| `assets/programs/<영문이름>/` | `icon.png`(128px), `screenshot.png` |

## Subdirectories
| Directory | Purpose |
|-----------|---------|
| `docs/` | 설계서와 디자인 미리보기(게시 제외) |

## For AI Agents

### Working In This Directory
- 상자·링크 추가는 데이터 파일만 고친다. HTML/CSS를 고치지 않는 구조를 유지한다.
- 외부 글꼴·스크립트·CDN, GitHub Pages 기본 제공 외 플러그인은 쓰지 않는다.
- 상자 제목은 `card_title` 단위 사이에서만 줄이 바뀐다.
- 개인정보(이메일·실명)를 넣지 않는다. 저장소는 공개이므로 올라갈 내용을 push 전에 사용자에게 보여 준다.
- 폴더 구조·주요 파일·빌드 방법이 바뀌면 이 파일도 같은 커밋에서 고친다.

### Testing Requirements
- `jekyll build`가 오류 없이 끝나는지, `jekyll serve`로 첫 화면·상자 이동·좁은 화면(375px)을 확인한다.
- push 후 GitHub Pages 빌드 성공을 확인한다.

## Dependencies
Jekyll(GitHub Pages 기본 제공). GitHub 아이콘은 Simple Icons(CC0).

## Manual Notes

Notes under this heading are written by humans and preserved on regeneration.
