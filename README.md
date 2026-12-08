# 단단콩 디지털 템플릿 쇼룸

단단콩이 직접 만든 디지털 템플릿과 외주 서비스를 한 페이지에 모은 쇼룸입니다.
GitHub Pages로 배포되며, 정적 파일만으로 동작합니다.

- 주소: https://dandankong95.github.io/dandan-showroom/
- 상품: 스마트스토어 아틀리에 달빛 3종 · 크몽 15건(템플릿 6 · 외주 9) · 래피드 6종 · 마플샵 굿즈 숍

## 고치기

`index.html`은 `build.py`가 만듭니다. 상품을 추가하거나 문구를 바꿀 때는 `build.py`의 `ITEMS`를 고치고 다시 실행하세요.

```bash
python3 build.py          # index.html 생성
python3 make_assets.py    # og.png · apple-touch-icon.png 생성
```

## 원칙

- 링크는 실제 판매 페이지에서 확인한 것만 넣습니다(2026-12-08 기준 HTTP 200 + 페이지 제목 확인).
- 가격은 확인 시점 기준이며, 판매처에 표시되는 가격이 우선입니다.
- 개인정보를 저장하지 않습니다. 검색어·탭 선택은 브라우저 안에서만 쓰입니다.
