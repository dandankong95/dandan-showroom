# -*- coding: utf-8 -*-
"""단단콩 디지털 템플릿 쇼룸 (index.html) 생성기.

링크는 전부 실제 판매 페이지에서 확인한 것만 넣는다.
2026-12-08 확인: 스마트스토어 naver.me 3건(307 → 상품 페이지), 크몽 gig 15건(title 일치),
래피드 6건(title·price 일치), 마플샵 스토어 200.
"""
import html

ITEMS = [
    # ── 스마트스토어 · 아틀리에 달빛 ────────────────────────────────
    dict(cat="planner", plat="스마트스토어", title="2027 만년형 가계부 · 플래너 7종 풀세트",
         price="4,900원", badge="오픈특가", url="https://naver.me/FJOSEouG",
         points=["습관 · 예산 · 주간 · 하루 · 지출 · 무지출까지 7장",
                 "프린트해서 바로 쓰는 A4 PDF",
                 "아이패드·굿노트에 넣어도 그대로"],
         desc="한 해를 한 세트로 정리하고 싶을 때 먼저 꺼내는 기본 구성이에요."),
    dict(cat="ebook", plat="스마트스토어", title="체험단 · 기자단 복붙 신청멘트 30선",
         price="9,900원", badge="NEW", url="https://naver.me/xSBXqdT6",
         points=["23쪽 PDF · 신청멘트 30종",
                 "원고 구조 8단 + 14일 복구 루틴",
                 "블로그 · 인스타 · 스레드별 체크"],
         desc="처음 신청할 때 제일 막히는 '뭐라고 쓰지'를 그대로 붙여 쓰게 만들었어요."),
    dict(cat="ebook", plat="스마트스토어", title="2026 · 2027 자취생 · 청년 지원금 총정리",
         price="9,900원", badge="NEW", url="https://naver.me/FTdlaJIe",
         points=["25쪽 PDF · 신청 순서까지 정리",
                 "월세지원 · 주거급여 · 교통비 · 통신비",
                 "청약통장 · 연말정산 월세 세액공제"],
         desc="받을 수 있는 돈만 골라 담았어요. 조건과 서류를 한 줄씩 적어 뒀습니다."),

    # ── 크몽 템플릿 · 전자책 ────────────────────────────────────────
    dict(cat="planner", plat="크몽", title="하루 한 줄 감성 필사노트 30일 A4 인쇄용 PDF",
         price="10,000원", url="https://kmong.com/gig/884849",
         points=["30일 · 하루 한 줄 필사", "A4 인쇄용 PDF", "손글씨 연습 · 마음 정리용"],
         desc="하루 끝에 한 줄만 적는 습관. 프린트해서 책상에 두고 써요."),
    dict(cat="planner", plat="크몽", title="2027 월간주간 체험단 관리 플래너 굿노트 PDF",
         price="10,000원", url="https://kmong.com/gig/884920",
         points=["2027 월간 · 주간 구성", "굿노트 필기용 PDF", "마감 · 정산 칸 포함"],
         desc="체험단 마감이 겹치는 달에 쓰는 플래너예요. 쓰는 칸만 남겼어요."),
    dict(cat="office", plat="크몽", title="노션 체험단 협찬 수익관리 트래커 템플릿",
         price="12,000원", url="https://kmong.com/gig/885041",
         points=["노션 복제용 템플릿", "캠페인 · 마감 · 수익 DB", "정산 현황 한눈에"],
         desc="어디까지 했고 얼마 들어오는지를 노션 한 장에서 보게 만들었어요."),
    dict(cat="office", plat="크몽", title="N잡러 수입 경비 체험단 정산 엑셀 자동화 양식",
         price="15,000원", url="https://kmong.com/gig/885054",
         points=["수입 · 경비 자동 계산", "3.3% 원천징수 칸", "월별 합계 자동"],
         desc="엑셀에 적기만 하면 합계와 세금이 따라오는 양식이에요."),
    dict(cat="office", plat="크몽", title="노션 체험단 트래커 + 엑셀 정산 + 프롬프트 50선",
         price="29,000원", badge="세트", url="https://kmong.com/gig/885073",
         points=["노션 트래커 + 엑셀 정산 + 프롬프트 50선", "하나씩 사면 39,000원 · 세트는 29,000원", "세팅 가이드 포함"],
         desc="관리 · 정산 · 글쓰기까지 한 번에 필요한 사람을 위한 묶음이에요."),
    dict(cat="ebook", plat="크몽", title="AI 글쓰기 프롬프트 50선 (블로그 · 인스타 · 숏폼)",
         price="12,000원", url="https://kmong.com/gig/885064",
         points=["프롬프트 50개", "블로그 · 인스타 · 숏폼별", "복붙해서 바로 쓰는 형태"],
         desc="AI가 써 준 글이 밋밋할 때, 문장을 살리는 질문만 모았어요."),

    # ── 래피드 ──────────────────────────────────────────────────────
    dict(cat="planner", plat="래피드", title="2027 만년형 가계부 플래너 7종 풀세트 PDF",
         price="5,000원", url="https://www.latpeed.com/products/WmxTd",
         points=["아이패드 · 굿노트 · 인쇄 겸용", "스마트스토어와 같은 7종 구성", "결제 후 바로 다운로드"],
         desc="스마트스토어와 같은 세트를 래피드에서도 살 수 있어요."),
    dict(cat="ebook", plat="래피드", title="체험단 · 기자단 복붙 신청멘트 30선 & 합격 원고 구조 PDF",
         price="6,900원", url="https://www.latpeed.com/products/FgCVt",
         points=["신청멘트 30선 + 원고 구조", "블로그 · 인스타 · 스레드 · 기자단별 체크", "저품질 피하는 법 수록"],
         desc="신청 단계에서 떨어지지 않게 만드는 문장만 담았어요."),
    dict(cat="ebook", plat="래피드", title="2026~2027 자취생 · 청년 월세 · 생활 지원금 총정리 PDF",
         price="7,900원", url="https://www.latpeed.com/products/hxGDg",
         points=["청년월세지원 · 월세 세액공제", "교통비 환급 · 도시가스 캐시백", "청약통장까지 한 번에"],
         desc="내 조건에 맞는 것부터 찾아 신청하도록 순서대로 적었어요."),
    dict(cat="ebook", plat="래피드", title="체험단 · 기자단 당첨률 높이는 지원멘트 & 후기 템플릿 40선 PDF",
         price="7,900원", url="https://www.latpeed.com/products/McP08",
         points=["지원 · 일정 조율 · 후기 문구 40개", "19쪽 PDF", "그대로 고쳐 쓰는 템플릿"],
         desc="연락하고 조율하고 후기 쓰는 말까지 한 파일에 모았어요."),
    dict(cat="ebook", plat="래피드", title="블로그 · 스레드 · 릴스 터지는 제목 카피 120선 PDF",
         price="9,900원", url="https://www.latpeed.com/products/-SF82",
         points=["제목 공식 120개", "18쪽 PDF", "조회수 부르는 구조별 예시"],
         desc="제목만 바꿔도 조회수가 달라지는 걸 직접 겪고 만든 카피예요."),
    dict(cat="ebook", plat="래피드", title="블로그 · 스레드 첫 문장 후킹 카피 100선 PDF",
         price="7,900원", url="https://www.latpeed.com/products/_1FHA",
         points=["도입 3초를 잡는 시작 문장 100개", "빈칸 템플릿", "30일 캘린더"],
         desc="첫 문장에서 넘기지 않게 하는 문장 100개를 정리했어요."),

    # ── 크몽 외주 · 서비스 ─────────────────────────────────────────
    dict(cat="service", plat="크몽", title="쇼핑몰 상세페이지와 썸네일 제작",
         price="25,000원부터", badge="NEW", url="https://kmong.com/gig/895441",
         points=["상세페이지 1장(8~10컷) · 기획·카피 정리", "썸네일 9,000원 · 배너 7,000원부터 추가", "3 · 4 · 6일 작업"],
         desc="상품 사진과 정보만 주시면 판매처 규격에 맞춰 상세페이지를 만들어 드려요."),
    dict(cat="service", plat="크몽", title="PDF 전자책 · 리포트 · 가이드북 편집 디자인",
         price="30,000원부터", badge="NEW", url="https://kmong.com/gig/896004",
         points=["10 · 25 · 40쪽 · 표지+내지", "인쇄용 PDF + 편집 가능한 PPTX", "표 · 체크리스트 · 목차 구성"],
         desc="워드·한글·구글독스 원고를 읽기 좋은 A4 PDF 책으로 편집해 드려요."),
    dict(cat="service", plat="크몽", title="촬영 없이 AI로 제품 연출컷 배너 제작",
         price="39,000원부터", url="https://kmong.com/gig/887738",
         points=["제품 사진만 주면 연출컷 · 배너", "촬영 · 스튜디오 없이 진행", "상세페이지 · SNS 규격"],
         desc="사진관 갈 시간 없이 올려야 할 때 쓰는 방법이에요."),
    dict(cat="service", plat="크몽", title="유튜브 쇼츠 · 릴스 숏폼 영상 편집 제작 대행",
         price="25,000원부터", url="https://kmong.com/gig/896015",
         points=["20 · 30 · 45초 러닝타임", "자막 · 컷편집 · BGM", "3 · 4 · 5일 작업"],
         desc="찍어 둔 영상만 있으면 매일 올릴 수 있게 편집해 드려요."),
    dict(cat="service", plat="크몽", title="24시간 채널 문의 FAQ 응대 세팅",
         price="39,000원부터", url="https://kmong.com/gig/887739",
         points=["문의 답변 FAQ 세팅", "놓친 문의 줄이기", "채널 운영 대행"],
         desc="답장이 늦어 손님을 놓칠 때, 자주 오는 질문부터 정리해요."),
    dict(cat="service", plat="크몽", title="포털 지도 · 배달앱 리뷰 응대 월 관리 대행",
         price="100,000원부터", url="https://kmong.com/gig/884815",
         points=["플레이스 · 배달앱 리뷰 응대", "월 단위 관리", "리뷰 톤 통일"],
         desc="가게 리뷰에 매일 답을 달 시간이 없을 때 맡기시는 일이에요."),
    dict(cat="service", plat="크몽", title="온라인 스토어 상세페이지 카피 기획과 카드뉴스 제작",
         price="50,000원부터", url="https://kmong.com/gig/884827",
         points=["상세페이지 카피 기획", "카드뉴스 제작", "모바일 최적화"],
         desc="상품은 좋은데 설명이 아쉬울 때 문장부터 다시 잡아 드려요."),
    dict(cat="service", plat="크몽", title="부모님 결혼기념일 맞춤 스토리북 · 감성 포토북 PDF",
         price="39,000원부터", url="https://kmong.com/gig/884359",
         points=["사진 + 이야기로 만드는 포토북", "인쇄용 · PDF 납품", "기념일 선물용"],
         desc="사진첩에만 있던 사진을 한 권의 이야기로 엮어 드려요."),
    dict(cat="service", plat="크몽", title="블로그 · 인스타그램 월 관리 대행 (기획부터 발행까지)",
         price="250,000원부터", url="https://kmong.com/gig/884798",
         points=["월 단위 기획 · 작성 · 발행", "블로그 · 인스타 동시 운영", "리포트 제공"],
         desc="매일 올려야 하는 계정을 한 달 단위로 맡기는 구성이에요."),
    dict(cat="service", plat="크몽", title="캐릭터 QR코드 맞춤 명함 디자인",
         price="19,000원부터", badge="NEW", url="https://kmong.com/gig/897643",
         points=["캐릭터 · QR 양면 명함", "업종별 샘플 3종", "3 · 5 · 7일 작업"],
         desc="내 분위기를 닮은 캐릭터와 예약 링크 QR을 한 장에 담아 드려요."),
    dict(cat="service", plat="크몽", title="감성 모바일 청첩장 · 웨딩 4컷툰 제작",
         price="39,000원부터", badge="NEW", url="https://kmong.com/gig/897579",
         points=["모바일 청첩장 + 웨딩 4컷툰", "링크 · QR로 바로 공유", "5 · 5 · 7일 작업"],
         desc="두 사람의 이야기를 담은 청첩장을 링크 한 줄로 보내세요."),
    dict(cat="service", plat="크몽", title="브랜드 제품 홍보 4컷 인스타툰",
         price="15,000원부터", badge="NEW", url="https://kmong.com/gig/896690",
         points=["제품 홍보 4컷 만화", "인스타 · 스레드 규격", "2 · 3 · 4일 작업"],
         desc="제품 설명을 4컷 만화로 바꿔 끝까지 보게 만들어요."),
    dict(cat="service", plat="크몽", title="인스타 · 스레드 카드뉴스 기획 · 디자인",
         price="15,000원부터", badge="NEW", url="https://kmong.com/gig/896636",
         points=["카드뉴스 5~10장", "기획 · 카피 포함", "2 · 3 · 4일 작업"],
         desc="알리고 싶은 내용을 한 장씩 넘기는 카드뉴스로 만들어 드려요."),
]

GOODS = dict(
    title="마플샵 · LUNEMOA 루네모아",
    sub="폰케이스 · 후드티 · 모찌 굿즈 24종",
    points=["스타리 나이트 젤리 19,900원",
            "버터 크림 리본 범퍼 22,900원",
            "빈티지 플라워 유광 범퍼 22,900원"],
    url="https://marpple.shop/kr/lunemoa",
)

LINKS = [
    dict(icon="🛍️", title="단단콩 픽", sub="꿀템 · 숙소 · 레시피 큐레이션 49개",
         url="https://dandankong95.github.io/dandan-pick/"),
    dict(icon="🔮", title="달빛콩 타로", sub="카드 한 장으로 보는 오늘의 운세",
         url="https://dandankong95.github.io/dandan-tarot/"),
    dict(icon="🏪", title="아틀리에 달빛", sub="스마트스토어에서 세트로 보기",
         url="https://smartstore.naver.com/atelierdalbit"),
]

CATS = [
    ("all", "전체"),
    ("planner", "플래너·가계부"),
    ("office", "노션·엑셀"),
    ("ebook", "전자책·프롬프트"),
    ("service", "외주·서비스"),
    ("goods", "굿즈"),
]
CATLABEL = dict(CATS)
CATDESC = {
    "planner": "한 해를 적어 두는 종이들",
    "office": "노션 · 엑셀로 관리하는 판",
    "ebook": "읽고 바로 쓰는 PDF",
    "service": "제가 직접 만들어 드리는 일",
    "goods": "손에 잡히는 굿즈",
}
PLAT_CLASS = {"스마트스토어": "sm", "크몽": "km", "래피드": "lp", "마플샵": "mp"}

e = html.escape
digital = len([i for i in ITEMS if i["cat"] != "goods"])


def card(i, it):
    no = "%02d" % i
    badge = f'<span class="badge">{e(it["badge"])}</span>' if it.get("badge") else ""
    points = "".join(f"<li>{e(p)}</li>" for p in it["points"])
    search = e((it["title"] + " " + it["desc"] + " " + " ".join(it["points"]) + " " + it["plat"]).lower())
    return f"""      <article class="card" data-cat="{it['cat']}" data-search="{search}">
        {badge}
        <div class="card-head">
          <span class="plat {PLAT_CLASS[it['plat']]}">{e(it['plat'])}</span>
          <span class="cat-chip">{e(CATLABEL[it['cat']])}</span>
        </div>
        <h3><a href="{e(it['url'])}" target="_blank" rel="noopener noreferrer">{e(it['title'])}</a></h3>
        <p class="desc">{e(it['desc'])}</p>
        <ul class="points">{points}</ul>
        <div class="card-foot">
          <span class="price">{e(it['price'])}</span>
          <a class="buy" href="{e(it['url'])}" target="_blank" rel="noopener noreferrer">바로 구매 <span aria-hidden="true">→</span></a>
        </div>
      </article>"""


cards = "\n".join(card(i + 1, it) for i, it in enumerate(ITEMS))
goods_points = "".join(f"<li>{e(p)}</li>" for p in GOODS["points"])
goods_card = f"""      <article class="card goods-card" data-cat="goods" data-search="{e((GOODS['title'] + GOODS['sub'] + ' 굿즈 폰케이스 마플샵').lower())}">
        <div class="card-head">
          <span class="plat mp">마플샵</span>
          <span class="cat-chip">굿즈</span>
        </div>
        <h3><a href="{e(GOODS['url'])}" target="_blank" rel="noopener noreferrer">{e(GOODS['title'])}</a></h3>
        <p class="desc">{e(GOODS['sub'])} · 주문하면 바로 제작에 들어가요.</p>
        <ul class="points">{goods_points}<li>그 외 24종은 스토어에서</li></ul>
        <div class="card-foot">
          <span class="price">19,900원부터</span>
          <a class="buy" href="{e(GOODS['url'])}" target="_blank" rel="noopener noreferrer">스토어 열기 <span aria-hidden="true">→</span></a>
        </div>
      </article>"""
cards = cards + "\n" + goods_card

tabs = "\n".join(
    f'        <button class="tab{" on" if k == "all" else ""}" type="button" data-filter="{k}" role="tab" aria-selected="{"true" if k == "all" else "false"}">{e(label)}</button>'
    for k, label in CATS
)
links = "\n".join(
    f"""        <a class="link-card" href="{e(l['url'])}" target="_blank" rel="noopener noreferrer">
          <span class="link-icon" aria-hidden="true">{l['icon']}</span>
          <span class="link-text"><b>{e(l['title'])}</b><span>{e(l['sub'])}</span></span>
          <span class="link-arrow" aria-hidden="true">↗</span>
        </a>"""
    for l in LINKS
)

HTML = f"""<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>단단콩 디지털 템플릿 쇼룸 · 만든 것만 파는 가게</title>
<meta name="description" content="플래너·가계부·노션·엑셀·전자책·프롬프트까지 단단콩이 직접 만든 디지털 템플릿 {digital}종과 외주 서비스. 스마트스토어·크몽·래피드에서 바로 구매하세요.">
<meta property="og:title" content="단단콩 디지털 템플릿 쇼룸">
<meta property="og:description" content="직접 만든 플래너·템플릿·전자책 {digital}종. 오픈특가 4,900원부터.">
<meta property="og:type" content="website">
<meta property="og:image" content="og.png">
<meta name="theme-color" content="#fbf3e8">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Crect width='64' height='64' rx='15' fill='%233b2136'/%3E%3Cpath d='M41 15a19 19 0 1 0 8 26 15 15 0 0 1-8-26z' fill='%23e7cfa5'/%3E%3C/svg%3E">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Gowun+Batang:wght@400;700&display=swap" rel="stylesheet">
<style>
:root {{
  --cream: #fbf3e8;
  --paper: #fffdf8;
  --paper2: #fdf6ea;
  --plum: #3b2136;
  --plum-mid: #684a5f;
  --plum-soft: #97798d;
  --gold: #b18a48;
  --gold-line: #e3cfa8;
  --ink: #2c1b26;
  --rose: #f4d9df;
  --peach: #f8e2cd;
  --lav: #e4ddf4;
  --mint: #d9ece2;
  --shadow: 0 1px 0 rgba(59,33,54,.04), 0 12px 26px -20px rgba(59,33,54,.6);
  --display: "Gowun Batang", "Nanum Myeongjo", "Apple SD Gothic Neo", serif;
  --body: -apple-system, BlinkMacSystemFont, "Apple SD Gothic Neo", "Pretendard", "Malgun Gothic", system-ui, sans-serif;
}}
@media (prefers-color-scheme: dark) {{
  :root {{
    --cream: #1a1017;
    --paper: #241720;
    --paper2: #2b1b26;
    --plum: #f7ece2;
    --plum-mid: #ddc4d4;
    --plum-soft: #b092a5;
    --gold: #ddb97c;
    --gold-line: #5b4331;
    --ink: #f3e8de;
    --rose: #4a2b36;
    --peach: #4a352a;
    --lav: #37304d;
    --mint: #27413a;
    --shadow: 0 1px 0 rgba(0,0,0,.35), 0 14px 28px -20px rgba(0,0,0,.95);
  }}
}}
* {{ box-sizing: border-box; }}
html {{ -webkit-text-size-adjust: 100%; scroll-behavior: smooth; }}
body {{
  margin: 0;
  color: var(--ink);
  background-color: var(--cream);
  background-image:
    radial-gradient(60% 34% at 8% 0%, rgba(244,217,223,.65), transparent 70%),
    radial-gradient(52% 30% at 92% 6%, rgba(228,221,244,.6), transparent 72%),
    radial-gradient(70% 34% at 50% 100%, rgba(217,236,226,.5), transparent 74%),
    repeating-linear-gradient(0deg, rgba(59,33,54,.012) 0 1px, transparent 1px 4px);
  font-family: var(--body);
  font-size: 15px;
  line-height: 1.62;
  -webkit-font-smoothing: antialiased;
}}
@media (prefers-color-scheme: dark) {{
  body {{ background-image: radial-gradient(60% 34% at 8% 0%, rgba(74,43,54,.6), transparent 70%), radial-gradient(52% 30% at 92% 6%, rgba(55,48,77,.6), transparent 72%); }}
}}
.wrap {{ width: 100%; max-width: 1120px; margin: 0 auto; padding: 0 18px; }}
a {{ color: inherit; }}

/* topbar */
.topbar {{
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  padding: 16px 0 4px; font-size: 10.5px; letter-spacing: .22em;
  text-transform: uppercase; color: var(--gold);
}}
.topbar .mark {{ display: flex; align-items: center; gap: 7px; font-weight: 700; }}
.topbar .dot {{ width: 6px; height: 6px; border-radius: 50%; background: var(--gold); }}
.topbar .date {{ color: var(--plum-soft); letter-spacing: .12em; }}

/* hero */
.hero {{ padding: 14px 0 4px; }}
.hero-card {{
  position: relative; overflow: hidden;
  border: 1px solid var(--gold-line); border-radius: 16px;
  padding: 26px 22px 22px;
  background: linear-gradient(165deg, var(--paper) 0%, var(--paper2) 58%, #fdf1e5 100%);
  box-shadow: var(--shadow);
}}
.hero-card::before {{
  content: ""; position: absolute; inset: 7px; border: 1px solid color-mix(in srgb, var(--gold-line) 55%, transparent);
  border-radius: 11px; pointer-events: none;
}}
.moon {{
  position: absolute; right: -34px; top: -40px; width: 210px; height: 210px;
  color: var(--gold); opacity: .32; pointer-events: none;
}}
.overline {{
  position: relative; margin: 0 0 10px; font-size: 10.5px; letter-spacing: .3em;
  text-transform: uppercase; color: var(--gold);
}}
h1 {{
  position: relative; margin: 0 0 10px;
  font-family: var(--display); font-weight: 700;
  font-size: clamp(29px, 7.6vw, 46px); line-height: 1.24; letter-spacing: -.015em;
  color: var(--plum);
}}
.lead {{ position: relative; margin: 0; max-width: 40em; color: var(--plum-mid); font-size: 14px; }}
.lead b {{ color: var(--plum); font-weight: 600; }}
.hero-stats {{
  position: relative; display: flex; flex-wrap: wrap; gap: 6px 16px;
  margin-top: 18px; padding-top: 14px; border-top: 1px solid var(--gold-line);
  font-size: 12px; color: var(--plum-soft);
}}
.hero-stats b {{ color: var(--plum); font-weight: 700; }}

/* open deal */
.deal {{
  position: relative; display: flex; align-items: center; gap: 16px; flex-wrap: wrap;
  margin: 16px 0 0; padding: 16px 18px;
  border: 1px solid var(--gold); border-radius: 14px;
  background: linear-gradient(120deg, var(--rose) 0%, var(--peach) 52%, var(--paper) 100%);
  box-shadow: var(--shadow);
}}
@media (prefers-color-scheme: dark) {{
  .deal {{ background: linear-gradient(120deg, #45262f 0%, #3d2d24 52%, var(--paper) 100%); }}
}}
.deal-tag {{
  flex: none; font-size: 10px; font-weight: 700; letter-spacing: .1em;
  color: var(--paper); background: var(--plum);
  padding: 4px 9px; border-radius: 999px;
}}
@media (prefers-color-scheme: dark) {{ .deal-tag {{ background: var(--plum); color: #20131c; }} }}
.deal-body {{ flex: 1 1 220px; min-width: 0; }}
.deal-body b {{
  display: block; font-family: var(--display); font-size: 16.5px; line-height: 1.4; color: var(--plum);
}}
.deal-body span {{ display: block; margin-top: 3px; font-size: 12.5px; color: var(--plum-mid); }}
.deal-price {{ flex: none; text-align: right; }}
.deal-price .now {{ display: block; font-family: var(--display); font-weight: 700; font-size: 23px; color: var(--plum); line-height: 1.2; }}
.deal-price .was {{ display: block; font-size: 11px; color: var(--plum-soft); }}
.deal-go {{
  flex: none; display: inline-flex; align-items: center; gap: 6px;
  font-size: 13px; font-weight: 600; text-decoration: none;
  color: var(--paper); background: var(--plum);
  padding: 10px 16px; border-radius: 999px;
  box-shadow: 0 8px 18px -12px rgba(59,33,54,.9);
}}
.deal-go:hover {{ background: #50304a; }}
@media (max-width: 560px) {{
  .deal {{ flex-direction: column; align-items: stretch; gap: 12px; }}
  .deal-price {{ display: flex; align-items: baseline; justify-content: space-between; text-align: left; }}
  .deal-price .was {{ order: 2; }}
  .deal-go {{ justify-content: center; padding: 12px 16px; }}
}}
@media (prefers-color-scheme: dark) {{ .deal-go {{ color: #20131c; }} .deal-go:hover {{ background: #f6ece2; }} }}

/* toolbar */
.toolbar {{
  position: sticky; top: 0; z-index: 20;
  margin-top: 20px; padding: 10px 0 11px;
  background: color-mix(in srgb, var(--cream) 93%, transparent);
  backdrop-filter: blur(10px); -webkit-backdrop-filter: blur(10px);
  border-bottom: 1px solid var(--gold-line);
}}
.searchrow {{ display: flex; align-items: center; gap: 10px; }}
.search {{
  flex: 1 1 0; min-width: 0; display: flex; align-items: center; gap: 8px;
  background: var(--paper); border: 1px solid var(--gold-line); border-radius: 999px; padding: 9px 14px;
}}
.search svg {{ color: var(--gold); flex: none; }}
.search input {{
  flex: 1 1 auto; min-width: 0; border: 0; outline: 0; background: transparent;
  font-family: var(--body); font-size: 14.5px; color: var(--ink);
}}
.search input::placeholder {{ color: var(--plum-soft); }}
.count {{ flex: none; font-size: 11.5px; color: var(--plum-soft); white-space: nowrap; padding-right: 2px; }}
.count b {{ color: var(--plum); }}
.tabs {{
  display: flex; gap: 8px; margin-top: 10px;
  overflow-x: auto; overflow-y: hidden; scrollbar-width: none; -webkit-overflow-scrolling: touch; padding-bottom: 2px;
}}
.tabs::-webkit-scrollbar {{ display: none; }}
.tab {{
  flex: 0 0 auto; font-family: var(--body); font-size: 13px; font-weight: 500;
  color: var(--plum-mid); background: transparent;
  border: 1px solid var(--gold-line); border-radius: 999px;
  padding: 7px 13px; cursor: pointer;
  transition: background .18s, color .18s, border-color .18s;
}}
.tab:hover {{ border-color: var(--gold); color: var(--plum); }}
.tab.on {{
  background: var(--plum); color: var(--paper); border-color: var(--plum);
  box-shadow: inset 0 0 0 1px rgba(231,207,165,.5);
}}
@media (prefers-color-scheme: dark) {{ .tab.on {{ color: #20131c; }} }}

/* grid */
main {{ padding: 18px 0 6px; }}
.section-lead {{
  display: flex; align-items: baseline; gap: 10px; margin: 0 0 12px;
  font-size: 12px; color: var(--plum-soft);
}}
.section-lead b {{ font-family: var(--display); font-size: 15px; color: var(--plum); }}
.grid {{ display: grid; gap: 14px; grid-template-columns: minmax(0,1fr); }}
@media (min-width: 620px) {{ .grid {{ grid-template-columns: repeat(2, minmax(0,1fr)); gap: 16px; }} }}
@media (min-width: 980px) {{ .grid {{ grid-template-columns: repeat(3, minmax(0,1fr)); }} }}

.card {{
  position: relative; display: flex; flex-direction: column;
  background: var(--paper); border: 1px solid var(--gold-line); border-radius: 14px;
  box-shadow: var(--shadow); padding: 15px 16px 0;
  transition: transform .18s ease, border-color .18s ease, box-shadow .18s ease;
}}
.card:hover {{ transform: translateY(-2px); border-color: var(--gold); }}
.card.hide {{ display: none; }}
.badge {{
  position: absolute; top: 13px; right: 14px; z-index: 2;
  font-size: 10px; font-weight: 700; letter-spacing: .05em;
  color: var(--paper); background: var(--gold); padding: 3px 7px; border-radius: 5px;
}}
@media (prefers-color-scheme: dark) {{ .badge {{ color: #20131c; }} }}
.card-head {{ display: flex; align-items: center; gap: 6px; padding-right: 66px; min-height: 22px; }}
.plat {{
  font-size: 10.5px; font-weight: 600; letter-spacing: .02em;
  padding: 2px 8px; border-radius: 999px; border: 1px solid transparent;
}}
.plat.sm {{ background: var(--mint); color: #1f5c47; border-color: #a9d3c2; }}
.plat.km {{ background: var(--peach); color: #8a4a1c; border-color: #ecc9a5; }}
.plat.lp {{ background: var(--lav); color: #4a3a78; border-color: #c9bde8; }}
.plat.mp {{ background: var(--rose); color: #8c3a55; border-color: #e8bcc9; }}
@media (prefers-color-scheme: dark) {{
  .plat.sm {{ color: #bfe6d6; }} .plat.km {{ color: #f4cfae; }}
  .plat.lp {{ color: #d8cdf5; }} .plat.mp {{ color: #f3c8d5; }}
}}
.cat-chip {{ font-size: 10.5px; color: var(--plum-soft); }}
.card h3 {{
  margin: 9px 0 0; font-family: var(--display); font-size: 16.5px; font-weight: 700;
  line-height: 1.42; letter-spacing: -.005em; color: var(--plum);
}}
.card h3 a {{ text-decoration: none; }}
.card h3 a:hover {{ text-decoration: underline; text-underline-offset: 3px; text-decoration-color: var(--gold-line); }}
.desc {{ margin: 7px 0 0; font-size: 12.8px; color: var(--plum-mid); }}
.points {{
  margin: 10px 0 0; padding: 0; list-style: none;
  display: flex; flex-direction: column; gap: 4px; font-size: 12px; color: var(--plum-mid);
}}
.points li {{ position: relative; padding-left: 11px; }}
.points li::before {{
  content: ""; position: absolute; left: 0; top: .62em;
  width: 4px; height: 4px; border-radius: 50%; background: var(--gold); opacity: .8;
}}
.card-foot {{
  display: flex; align-items: center; justify-content: space-between; gap: 10px;
  margin-top: auto; padding: 12px 0 13px; border-top: 1px dashed var(--gold-line);
  transform: translateY(0);
}}
.card .points {{ margin-bottom: 12px; }}
.price {{ font-family: var(--display); font-weight: 700; font-size: 16px; color: var(--plum); white-space: nowrap; }}
.buy {{
  flex: none; display: inline-flex; align-items: center; gap: 5px;
  font-size: 12.5px; font-weight: 600; text-decoration: none;
  color: var(--paper); background: var(--plum);
  padding: 8px 14px; border-radius: 999px;
  transition: background .16s, transform .16s;
}}
.buy:hover {{ background: #52304a; transform: translateX(1px); }}
@media (prefers-color-scheme: dark) {{ .buy {{ color: #20131c; }} .buy:hover {{ background: #f6ece2; }} }}
.goods-card {{ background: linear-gradient(170deg, var(--paper) 0%, #fdf0f3 100%); }}
@media (prefers-color-scheme: dark) {{ .goods-card {{ background: linear-gradient(170deg, var(--paper) 0%, #3a2431 100%); }} }}

.empty {{
  display: none; text-align: center; padding: 42px 12px; color: var(--plum-mid);
  border: 1px dashed var(--gold-line); border-radius: 14px; background: var(--paper2);
}}
.empty.show {{ display: block; }}
.empty strong {{ display: block; font-family: var(--display); font-size: 17px; color: var(--plum); margin-bottom: 6px; }}

/* connections */
.more {{ margin: 34px 0 0; }}
.more h2 {{
  margin: 0 0 12px; font-family: var(--display); font-size: 19px; color: var(--plum); letter-spacing: -.01em;
}}
.more h2 small {{ display: block; margin-top: 4px; font-family: var(--body); font-size: 12px; font-weight: 400; color: var(--plum-soft); }}
.links {{ display: grid; gap: 10px; grid-template-columns: minmax(0,1fr); }}
@media (min-width: 720px) {{ .links {{ grid-template-columns: repeat(3, minmax(0,1fr)); }} }}
.link-card {{
  display: flex; align-items: center; gap: 12px;
  padding: 14px 15px; text-decoration: none;
  background: var(--paper); border: 1px solid var(--gold-line); border-radius: 13px;
  box-shadow: var(--shadow); transition: border-color .16s, transform .16s;
}}
.link-card:hover {{ border-color: var(--gold); transform: translateY(-1px); }}
.link-icon {{ font-size: 20px; line-height: 1; flex: none; }}
.link-text {{ flex: 1 1 auto; min-width: 0; }}
.link-text b {{ display: block; font-family: var(--display); font-size: 14.5px; color: var(--plum); }}
.link-text span {{ display: block; font-size: 11.5px; color: var(--plum-soft); }}
.link-arrow {{ flex: none; color: var(--gold); font-size: 13px; }}

/* footer */
footer {{
  margin-top: 30px; padding: 22px 0 calc(32px + env(safe-area-inset-bottom));
  border-top: 1px solid var(--gold-line); color: var(--plum-soft);
  font-size: 11.5px; line-height: 1.78;
}}
footer h3 {{ margin: 0 0 5px; font-family: var(--display); font-size: 12.5px; color: var(--plum); }}
footer section + section {{ margin-top: 13px; }}
footer .fine {{ margin: 16px 0 0; font-size: 11px; }}
footer .mark {{ color: var(--gold); }}

.toast {{
  position: fixed; left: 50%; bottom: calc(22px + env(safe-area-inset-bottom));
  transform: translate(-50%, 14px); opacity: 0; pointer-events: none;
  background: var(--plum); color: var(--paper);
  font-size: 12.5px; padding: 9px 16px; border-radius: 999px;
  transition: opacity .2s, transform .2s; z-index: 60;
  box-shadow: 0 10px 24px -12px rgba(0,0,0,.6);
}}
.toast.show {{ opacity: 1; transform: translate(-50%, 0); }}
@media (prefers-reduced-motion: reduce) {{ * {{ transition: none !important; animation: none !important; }} html {{ scroll-behavior: auto; }} }}
</style>
</head>
<body>
<div class="wrap">

  <div class="topbar">
    <span class="mark"><span class="dot"></span>DANDANKONG · SHOWROOM</span>
    <span class="date">가격 기준 2026.12.08</span>
  </div>

  <header class="hero">
    <div class="hero-card">
      <svg class="moon" viewBox="0 0 120 120" aria-hidden="true">
        <path d="M76 8a52 52 0 1 0 34 78A44 44 0 0 1 76 8z" fill="none" stroke="currentColor" stroke-width="1"/>
        <path d="M76 8a52 52 0 1 0 34 78A44 44 0 0 1 76 8z" fill="currentColor" opacity=".08"/>
      </svg>
      <p class="overline">Atelier Dalbit · Showroom</p>
      <h1>단단콩<br>디지털 템플릿 쇼룸</h1>
      <p class="lead">직접 만든 플래너 · 템플릿 · 전자책, 그리고 만들어 드리는 일까지.<br>
        <b>스마트스토어 · 크몽 · 래피드</b> 어디서 사도 같은 물건이에요.</p>
      <div class="hero-stats">
        <span>상품 <b>{digital}</b>종</span>
        <span>판매처 <b>3곳</b></span>
        <span>굿즈 <b>24종</b></span>
        <span>최저 <b>4,900원</b></span>
      </div>
    </div>

    <div class="deal">
      <span class="deal-tag">OPEN 특가</span>
      <div class="deal-body">
        <b>2027 만년형 가계부 · 플래너 7종 풀세트</b>
        <span>가계부·습관·지출·무지출·위클리·데일리까지 7장 · 인쇄해서 바로 쓰는 PDF</span>
      </div>
      <div class="deal-price">
        <span class="now">4,900원</span>
        <span class="was">스마트스토어 아틀리에 달빛</span>
      </div>
      <a class="deal-go" href="https://naver.me/FJOSEouG" target="_blank" rel="noopener noreferrer">오픈특가로 보기 <span aria-hidden="true">→</span></a>
    </div>
  </header>

  <div class="toolbar">
    <div class="searchrow">
      <label class="search">
        <svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true"><circle cx="11" cy="11" r="6.5" fill="none" stroke="currentColor" stroke-width="1.8"/><path d="M16 16l4.5 4.5" stroke="currentColor" stroke-width="1.8"/></svg>
        <input id="q" type="search" placeholder="가계부, 노션, 프롬프트, 숏폼…" autocomplete="off" aria-label="상품 검색">
      </label>
      <span class="count" id="count" aria-live="polite"><b>{digital + 1}</b>개</span>
    </div>
    <nav class="tabs" role="tablist" aria-label="카테고리">
{tabs}
    </nav>
  </div>

  <main>
    <div class="section-lead"><b id="title">전체</b><span id="subtitle">만든 것 전부 · 판매처 표시</span></div>
    <div class="grid" id="grid">
{cards}
    </div>
    <div class="empty" id="empty">
      <strong>아직 없는 것 같아요</strong>
      다른 말로 찾아보거나 <b>전체</b>로 돌아가 볼까요?
    </div>
  </main>

  <section class="more">
    <h2>단단콩의 다른 방<small>같이 보면 좋은 페이지</small></h2>
    <div class="links">
{links}
    </div>
  </section>

  <footer>
    <section>
      <h3>가격과 구매</h3>
      가격은 <b>2026년 12월 8일 확인 기준</b>이에요. 판매처 사정으로 바뀔 수 있으니, 링크를 눌렀을 때 보이는 가격이 우선이에요.
      결제·다운로드·환불은 각 판매처(스마트스토어 · 크몽 · 래피드 · 마플샵)의 정책을 따라요.
    </section>
    <section>
      <h3>파는 곳</h3>
      스마트스토어 <b>아틀리에 달빛</b> · 크몽 <b>단단콩</b> · 래피드 <b>단단콩의 취향기록</b> · 마플샵 <b>LUNEMOA 루네모아</b> — 모두 단단콩이 직접 만들고 파는 상품이에요.
    </section>
    <section>
      <h3>개인정보</h3>
      이 페이지는 개인정보를 저장하지 않아요. 검색어와 탭 선택은 브라우저 안에서만 쓰이고 어디로도 보내지 않아요. 로그인도, 결제 정보 입력도 없어요.
    </section>
    <p class="fine"><span class="mark">✦</span> 단단콩 · 아틀리에 달빛 · 2026</p>
  </footer>
</div>

<div class="toast" id="toast" role="status" aria-live="polite"></div>

<script>
(function () {{
  var grid = document.getElementById('grid');
  var cards = Array.prototype.slice.call(grid.querySelectorAll('.card'));
  var tabs = Array.prototype.slice.call(document.querySelectorAll('.tab'));
  var q = document.getElementById('q');
  var countEl = document.getElementById('count');
  var empty = document.getElementById('empty');
  var titleEl = document.getElementById('title');
  var subEl = document.getElementById('subtitle');
  var total = cards.length;
  var active = 'all';
  var LABELS = {{"all": ["전체", "만든 것 전부 · 판매처 표시"], "planner": ["플래너·가계부", "기록하는 종이들"], "office": ["노션·엑셀", "관리하는 판"], "ebook": ["전자책·프롬프트", "읽고 바로 쓰는 PDF"], "service": ["외주·서비스", "직접 만들어 드리는 일"], "goods": ["굿즈", "손에 잡히는 것"]}};

  function apply() {{
    var term = (q.value || '').trim().toLowerCase();
    var shown = 0;
    cards.forEach(function (c) {{
      var okCat = active === 'all' || c.getAttribute('data-cat') === active;
      var okTerm = !term || c.getAttribute('data-search').indexOf(term) !== -1;
      var show = okCat && okTerm;
      c.classList.toggle('hide', !show);
      if (show) shown++;
    }});
    countEl.innerHTML = '<b>' + shown + '</b>개' + (shown === total ? '' : ' / ' + total);
    empty.classList.toggle('show', shown === 0);
  }}

  function setActive(key) {{
    var found = false;
    tabs.forEach(function (t) {{
      var on = t.getAttribute('data-filter') === key;
      t.classList.toggle('on', on);
      t.setAttribute('aria-selected', on ? 'true' : 'false');
      if (on) found = true;
    }});
    active = found ? key : 'all';
    var l = LABELS[active];
    titleEl.textContent = l[0];
    subEl.textContent = l[1];
    apply();
  }}

  tabs.forEach(function (t) {{
    t.addEventListener('click', function () {{
      var key = t.getAttribute('data-filter');
      setActive(key);
      if (history.replaceState) {{
        history.replaceState(null, '', key === 'all' ? location.pathname + location.search : '#' + key);
      }}
      t.scrollIntoView({{ block: 'nearest', inline: 'center' }});
    }});
  }});

  q.addEventListener('input', apply);

  var deep = (location.hash || '').replace('#', '');
  if (deep) setActive(deep);

  apply();
}})();
</script>
</body>
</html>
"""

with open("index.html", "w", encoding="utf-8") as f:
    f.write(HTML)

print("items:", len(ITEMS), "| digital:", digital)
