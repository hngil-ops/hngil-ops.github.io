# 민키 허브 (Minki Hub)

경흥일의 1인 사업 브랜드 **민키**의 공식 통합 허브 — GitHub Pages 정적 사이트(비용 0원).

- 라이브: https://hngil-ops.github.io/minki-hub/
- 배포 위치: `hngil-ops/hngil-ops.github.io` 저장소의 `minki-hub/` 폴더 (GitHub Pages legacy, `main` / root)
  - 별도 레포 `hngil-ops/minki-hub` 생성은 GitHub 연동 토큰 권한(403 Resource not accessible by integration)으로 막혀, 비어 있던 경로(`/minki-hub/` 404 확인)를 새로 만들어 배포함. 기존 `antonio-picks`·`dalbit-hospital` 페이지는 건드리지 않음.

## 구성

| 파일 | 내용 |
| --- | --- |
| `index.html` | 홈 — 브랜드 소개, 네 가지 허브, 운영 원칙, 공식 채널 |
| `fruit.html` | 🍊 민키 과일 — 쿠팡 판매 과일 4종·5옵션, 고르는 법·보관법, FAQ |
| `books.html` | 📚 전자책·서식 — 크몽 대표작·전체 라인업, 포스타입·Gumroad·Amazon KDP |
| `dohwa.html` | 💘 도화랩 — 무료 만세력·도화살·썸 궁합, 2027 심화 리포트 |
| `minkico.html` | 🏢 민키앤코·협업 — 상가 관리비 14항목 자동화, 패키지·포트폴리오 |
| `assets/style.css`, `assets/app.js` | 공통 스타일(라이트/다크)과 테마 토글 |
| `assets/og-image.png` | Open Graph 대표 이미지(1200×630) |
| `robots.txt`, `sitemap.xml`, `llms.txt` | 검색·AI 크롤러용 안내 |
| `aeo-check.html` | 🧭 AI 검색 노출(AEO·GEO) 무료 진단표 — 10문항 체크·노출 점수 자동 합산·기술 점검 |
| `shorts-sub.html` | 🎬 얼굴 없는 숏폼·쇼츠 월 구독 대행 제안서 (noindex) |
| `404.html` | GitHub Pages 404 페이지 |

## SEO · GEO · AEO

- 시맨틱 HTML5(`header`, `main`, `section`, `article`, `footer`) + 페이지별 `h1` 하나
- 페이지별 `<title>`, `<meta name="description">`, Open Graph, Twitter Card, canonical
- JSON-LD: `WebSite`·`Organization`·`CollectionPage`(홈), `ItemList`·`Product`/`Offer`(과일·전자책), `Service`(민키앤코), `WebApplication`(도화랩), `BreadcrumbList`, `FAQPage`
- `robots.txt`(AI 크롤러 포함 허용), `sitemap.xml`, `llms.txt`(AI 검색 인용용 요약)

## 수정 방법

1. 이 폴더의 HTML/CSS를 고칩니다. 공통 머리말·꼬리말은 페이지마다 들어 있으니 5개 HTML을 함께 고칩니다.
2. `hngil-ops.github.io` 저장소의 `minki-hub/`로 복사해 `main` 브랜치에 커밋·푸시하면 GitHub Pages가 자동 배포합니다.

```bash
git clone https://github.com/hngil-ops/hngil-ops.github.io.git
cp -r work/minki_hub/{*.html,assets,robots.txt,sitemap.xml,llms.txt,.nojekyll} work/_site_root_clone/minki-hub/
cd work/_site_root_clone && git add minki-hub && git commit -m "update minki-hub" && git push
```

## 데이터 출처

상품·가격·링크는 2026-12-26 기준으로 실제 판매 페이지(쿠팡 단축링크 302·크몽 gig 200·포스타입·Gumroad·Amazon·숨고 프로필)를 확인해 반영했습니다. 가격·재고는 판매처에서 수시로 변동될 수 있습니다.
