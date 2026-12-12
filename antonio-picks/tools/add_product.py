#!/usr/bin/env python3
"""안또니오 살림·쇼핑템 — 상품 1건 추가 도우미.

data/products.json 에 항목을 넣고, 썸네일 이미지를 320x320 정사각 JPEG 로
assets/thumbs/NN.jpg 에 저장합니다. 번호는 기존 최대 + 1 로 자동 부여.

사용 예:
  python3 tools/add_product.py \
    --title "무선 미니 전동 다지기 350ml" \
    --url https://link.coupang.com/a/XXXXXXXX \
    --price "1만 원대" --date 12.13 --tag "다지기 마늘 주방" \
    --thumb downloads/inpock_thumb_bofu_20261213_eve.png
"""
from __future__ import annotations

import argparse
import json
import os
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
JSON_PATH = os.path.join(ROOT, "data", "products.json")
THUMB_DIR = os.path.join(ROOT, "assets", "thumbs")


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--title", required=True, help="제품 이름 (브랜드·모델명 제외)")
    ap.add_argument("--url", required=True, help="제휴 링크")
    ap.add_argument("--price", default="", help="가격대 예: 1만 원대")
    ap.add_argument("--date", default="", help="표시용 날짜 예: 12.13")
    ap.add_argument("--tag", default="", help="검색 보조 키워드 (공백 구분)")
    ap.add_argument("--thumb", default="", help="썸네일 원본 이미지 경로")
    args = ap.parse_args()

    with open(JSON_PATH, encoding="utf-8") as f:
        data = json.load(f)

    products = data.get("products", [])
    num = max([p.get("num", 0) for p in products], default=0) + 1
    thumb_rel = ""

    if args.thumb:
        src = args.thumb
        if not os.path.isabs(src):
            src = os.path.join(ROOT, src)
        if not os.path.exists(src):
            print(f"썸네일 파일을 찾지 못했습니다: {args.thumb}", file=sys.stderr)
            return 1
        try:
            from PIL import Image
        except ImportError:
            print("Pillow 가 필요합니다: pip install Pillow", file=sys.stderr)
            return 1
        os.makedirs(THUMB_DIR, exist_ok=True)
        out_rel = f"assets/thumbs/{num:02d}.jpg"
        out_abs = os.path.join(ROOT, out_rel)
        im = Image.open(src).convert("RGB")
        w, h = im.size
        s = min(w, h)
        im = im.crop(((w - s) // 2, (h - s) // 2, (w - s) // 2 + s, (h - s) // 2 + s))
        im = im.resize((320, 320), Image.LANCZOS)
        im.save(out_abs, "JPEG", quality=86, optimize=True, progressive=True)
        thumb_rel = out_rel

    entry = {
        "num": num,
        "title": args.title,
        "price": args.price,
        "date": args.date,
        "tag": args.tag,
        "url": args.url,
        "thumb": thumb_rel,
    }
    products.insert(0, entry)
    data["products"] = products

    with open(JSON_PATH, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)
        f.write("\n")

    print(f"추가 완료: {num}. {args.title}")
    print(f"  링크   : {args.url}")
    print(f"  썸네일 : {thumb_rel or '(없음)'}")
    print("\n다음 명령으로 배포하세요:")
    print(f'  git add -A && git commit -m "add product: {args.title}" && git push')
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
