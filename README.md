# 2remind.github.io

개발한 프로그램을 상자로 보여 주는 개인 블로그. Jekyll(GitHub Pages 기본 제공 기능만 사용).
설계서: `docs/superpowers/specs/2026-12-17-blog-design.md`

## 프로그램 상자 추가

`_programs/<영문이름>.md` 파일 하나를 만들면 상자와 페이지가 생긴다. 앞머리는 기존 파일을 보고 따라 쓴다.

- `card_title`: 상자 제목. 목록 항목 사이에서만 줄이 바뀐다. 없으면 `title`을 쓴다.
- `order`: 상자 순서.
- `icon`, `screenshot`: `assets/programs/<영문이름>/` 아래에 둔다(아이콘 128px).
- `store_name`, `store_url`: 버튼 `<store_name>에서 받기`. `release_url`, `source_url`은 비우면 버튼이 없다.
- 프로그램 페이지는 위에서부터 `← 처음으로` / 아이콘 + 제목 / 스토어 버튼 / 대표 사진(`screenshot`) 순서이고, 그 아래는 파일 본문(`---` 아래)이 그대로 나온다. 본문은 마크다운으로 직접 쓴다. 한 줄 소개는 없다.

## 링크 아이콘 추가

`_data/links.yml`에 항목을 적고 `_includes/icons/<icon>.svg`를 둔다.

## 로컬 미리보기

```powershell
jekyll serve
```

## 출처·라이선스

GitHub 아이콘은 [Simple Icons](https://simpleicons.org)의 SVG 경로(CC0)를 썼다. 외부 글꼴·스크립트는 쓰지 않는다.
