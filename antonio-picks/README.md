# 안또니오 살림·쇼핑템

숏폼(유튜브 쇼츠 · 인스타 릴스 · 네이버 클립 · 틱톡)에 나온 제품을 **번호·이름으로 바로 찾는** 모바일 링크 페이지입니다.
GitHub Pages로 서빙되며, 상품은 `data/products.json` 한 곳에서만 관리합니다.

- 배포 주소: https://hngil-ops.github.io/antonio-picks/
- 저장소: `hngil-ops/hngil-ops.github.io` 의 **`antonio-picks/` 폴더** (main 브랜치 → Pages 자동 배포)
  - 이 GitHub 연결에는 새 저장소 생성 권한이 없어서, 공개 사이트 저장소 안의 하위 폴더로 올렸습니다.
  - 나중에 따로 `antonio-picks` 저장소를 만들면 이 폴더를 그대로 옮기고 Pages만 켜면 됩니다.
- 인포크링크(기존): https://link.inpock.co.kr/ant_onio_k

## 구조

```
index.html            화면 뼈대 (상단 제휴 고지 띠 · 프로필 · 검색 · 목록)
assets/style.css      스타일 (크림 베이지 · 흰 카드 · max-width 480px)
assets/app.js         목록 렌더 · 실시간 검색 · 링크 복사/공유
assets/profile.jpg    원형 프로필 이미지 (420×420)
assets/thumbs/NN.jpg  제품 썸네일 (320×320, 저장소 안 로컬 이미지)
data/products.json    상품 데이터 (여기만 고치면 됨)
tools/add_product.py  상품 1건 추가 도우미 (JSON + 썸네일 자동 처리)
```

## 새 상품 추가하는 법 (숏폼 발행할 때마다)

### 1) 도우미 스크립트로 추가 (권장)

```bash
python3 tools/add_product.py \
  --title "무선 미니 전동 다지기 350ml" \
  --url  "https://link.coupang.com/a/XXXXXXXX" \
  --price "1만 원대" \
  --date  "12.13" \
  --tag   "다지기 마늘 주방" \
  --thumb downloads/inpock_thumb_bofu_20261213_eve.png
```

- `--thumb` 이미지는 자동으로 정사각 크롭 → 320×320 → `assets/thumbs/NN.jpg` 로 저장됩니다.
- 번호는 기존 최대 번호 + 1 로 자동 부여되고, 페이지에서는 **최신 번호가 맨 위**에 옵니다.
- `--thumb` 을 생략하면 썸네일 없이 추가되니, 발행할 때 만든 860×860 인포크 썸네일을 그대로 넘기면 됩니다.

### 2) JSON 직접 편집

`data/products.json` 의 `products` 배열 **맨 앞**에 한 덩어리만 추가하고 `git push` 하면 됩니다.

```json
{
  "num": 19,
  "title": "제품 이름",
  "price": "1만 원대",
  "date": "12.13",
  "tag": "검색 보조 키워드",
  "url": "https://link.coupang.com/a/XXXXXXXX",
  "thumb": "assets/thumbs/19.jpg"
}
```

- `num` 은 겹치지 않게(최대 + 1), `thumb` 은 `assets/thumbs/` 안의 로컬 파일만 사용하세요(외부 이미지 핫링크 금지).
- 검색은 **번호(예: `16`, `05`)** 와 **이름·태그(예: `곰팡이`, `한라봉`, `다지기`)** 둘 다 됩니다.

### 3) 반영 확인

```bash
git add antonio-picks && git commit -m "add product: 제품명" && git push
```

푸시 후 1~2분 안에 GitHub Pages에 반영됩니다(캐시 때문에 안 보이면 새로고침).
`data/products.json` 은 캐시 없이 읽으므로, 상품만 추가할 때는 아래 버전 쿼리를 건드릴 필요가 없습니다.

> **CSS/JS를 고칠 때만** `index.html` 의 `assets/style.css?v=20261212` · `assets/app.js?v=20261212`
> 뒤 숫자를 오늘 날짜로 바꿔 주세요. 그래야 방문자 브라우저가 예전 파일을 쓰지 않습니다.

## 지켜야 할 것

- 상단 띠의 제휴 고지 문구는 **고정**입니다(쿠팡 파트너스 · 네이버 쇼핑커넥트 · 컬리큐레이터).
- 제품명은 영상에서 쓴 표현(상황어) 위주로, 브랜드·모델명은 넣지 않는 기존 원칙을 유지합니다.
- 가격은 `1만 원대` 같은 **가격대**로만 적습니다(판매처에서 수시로 바뀜).
- 썸네일은 저장소 안 로컬 이미지만. 외부 URL을 넣으면 깨질 수 있습니다.
