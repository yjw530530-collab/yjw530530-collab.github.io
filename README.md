# 올인원 스튜디오 — 무료 계산기 3종 + 통합 유입 허브

인테리어 평당 견적 · 연봉/프리랜서 실수령액 · 스마트스토어·쿠팡 마진 계산기를 한 페이지에 담은
**무료 계산기 사이트**와, 모든 수익 채널을 단계별(① 상담·견적 → ② 전자책 → ③ 디지털 템플릿·스티커 → ④ 무료 계산기·생활꿀템)로
연결한 **통합 유입 허브(`hub.html`)**입니다. 외부 CDN·프레임워크·서버가 필요 없습니다.

> **라이브 주소: https://yjw530530-collab.github.io/**
> **통합 허브: https://yjw530530-collab.github.io/hub.html**
> GitHub Pages(저장소 `yjw530530-collab.github.io`, 브랜치 `main` / root)로 배포되어 있습니다.

```
webtool-site/
├── index.html   ← 무료 계산기 3종 (CSS·JS 포함, 이 파일 하나로 동작)
├── hub.html     ← 통합 유입 허브 (단계별 카드 UI · SEO/OG · 다크/라이트)
├── play.html    ← 놀이터 (부업 유형 테스트 · 반응속도 · 오늘의 행운번호)
├── og.png       ← 계산기 페이지 공유 썸네일 (1200×630)
├── hub-og.png   ← 통합 허브 공유 썸네일 (1200×630, make_hub_og.py로 생성)
├── robots.txt
├── sitemap.xml
└── README.md
```

## 0. 통합 유입 허브(`hub.html`) 구성

- **헤더**: 올인원 스튜디오 · 양재욱 (인테리어·집수리 · 디지털 템플릿 · 전자책 · 생활꿀템)
- **① 집수리·인테리어 상담**: 크몽 `@올인원리모델링`, 당근 비즈니스 「올인원리모델링」
- **② 전자책·실전 매뉴얼**: 유페이퍼 작가 `allinonemodeling` — 1호 「인테리어 견적 손해 안 보는 법」(bookKey 358789), 2호 세금 정리 노트, 3호 소수리 매뉴얼
- **③ 디지털 템플릿·오디오팩·스티커**: MDMarket(딥워크 스튜디오, 6종) · Gumroad(3종) · 미리캔버스 디자인허브(`yangjaeug`) · LINE/OGQ(준비 중) · 오디오팩(준비 중)
- **④ 무료 계산기·생활꿀템**: 계산기 3종(`./#interior` 등) · 스마트스토어 「행복을 나누다」(`smartstore.naver.com/wodnr`) · 쿠팡파트너스 추천템 2종 · 유튜브 `@ssulmorelab` · 인스타 `@coupang_hottem_lab` · `@jachwi_hottem_lab`
- 계산기 결과 영역 하단에는 계산 결과와 이어지는 추천 카드가 계산기별로 다르게 연결됩니다(인테리어 → 크몽·전자책 1호·당근, 실수령 → 전자책 2호·프리랜서 템플릿, 마진 → 스마트스토어·MDMarket·Gumroad).

## 0-2. 놀이터(`play.html`) 구성

무료 미니 체험 3종으로 유입을 만들고, 결과 화면에서 허브·계산기·전자책으로 연결하는 공유형 페이지입니다.

- **① 2027 부업 유형 테스트**: 6문항 → 8유형(즉시 실행 장인·정밀 크래프터·팀 빌더·코치형·바이럴 마케터·콘텐츠 작가·커뮤니티 세일러·데이터 기획자) 결과 카드 + 유형별 추천 루트 링크
  - 공유 링크 규칙: `play.html?r=MSF` 처럼 유형 코드를 붙이면 그 결과가 바로 열립니다(카톡·X 공유에 사용).
  - 유형 코드: `M/K`(만들기/알리기) + `S/T`(혼자/함께) + `F/D`(빠르게/깊게)
- **② 0.1초 반응속도 테스트**: 5회 측정 → 평균으로 등급(번개 반사 ~ 느긋한 편), 최고 기록은 브라우저에만 저장(`play_best_ms`), 점수 공유 버튼
- **③ 오늘의 럭키 행운번호**: 날짜 + 기기 시드로 매일 자정에 새로 뽑히는 6개 번호·보너스·행운색·행운시간·한 줄 운세, 자정 카운트다운
- 공통: 다크/라이트(`theme` 키 공유), 연속 방문 스트릭 표시, 웹 공유(navigator.share) → 실패 시 링크 복사, AdSense 슬롯 `CONFIG.adsense`

## 1. 바로 열어보기

`index.html`을 더블클릭하면 브라우저에서 바로 열립니다(인터넷 없이도 계산 가능).
`hub.html`·`play.html`도 같은 폴더에서 바로 열립니다.

## 2. GitHub Pages로 무료 배포

1. GitHub에서 새 저장소를 만듭니다. (예: `webtool-site-public`, Public)
2. 이 폴더의 파일을 모두 업로드(또는 `git push`)합니다.
3. 저장소 → **Settings → Pages** → Source를 **Deploy from a branch**,
   Branch를 **main / (root)** 로 저장합니다.
4. 1~2분 뒤 `https://<아이디>.github.io/<저장소이름>/` 에서 열립니다.

커스텀 도메인을 붙이려면 같은 화면의 Custom domain에 도메인을 입력하고,
도메인 DNS에 CNAME(`<아이디>.github.io`)을 추가하면 됩니다.

## 3. 수익 링크 넣는 곳 (한 군데만 고치면 됩니다)

`index.html` 안의 `<script>` 맨 위 `CONFIG` 객체입니다.

```js
var CONFIG = {
  links: {
    kmong:         'https://kmong.com/@올인원리모델링',                       // 크몽 전문가 페이지
    daangn:        'https://business.daangn.com',                             // 당근 비즈니스
    ebook:         'https://allinonemodeling.upaper.kr',                      // 유페이퍼 작가 페이지
    ebook1:        'https://allinonemodeling.upaper.kr',                      // 전자책 1호
    ebook2:        'https://allinonemodeling.upaper.kr',                      // 전자책 2호
    mdmarket:      'https://md-marketplace.com/products/detail-page-copy-12blocks',
    mdmarket_docs: 'https://md-marketplace.com/products/freelancer-proposal-invoice-templates',
    gumroad:       'https://deepworkstudiohq.gumroad.com',
    smartstore:    'https://smartstore.naver.com/wodnr',                      // 스마트스토어 행복을 나누다
    coupang:       'https://link.coupang.com/a/jwEHdCwplQ',                   // 쿠팡파트너스 추천템
    hub:           'hub.html'                                                 // 통합 허브
  },
  adsense: {
    client: '',                    // 예: 'ca-pub-1234567890123456'
    slots: { top:'', interior:'', salary:'', margin:'' }
  }
};
```

- **애드센스**: 승인 후 `client`와 슬롯 ID를 넣으면 페이지 상단·각 계산기 결과 아래
  광고 자리에 자동으로 붙습니다. 비워두면 광고 자리는 화면에 보이지 않습니다.
- 광고 슬롯 위치는 `<!-- AdSense Slot: ... -->` 주석으로 표시해 두었습니다.
- 쿠팡파트너스·MDMarket 링크는 `rel="sponsored"`가 붙어 있어 검색 정책상 안전합니다.

## 4. 계산 기준 (2026년)

| 항목 | 값 | 비고 |
|---|---|---|
| 국민연금 | 4.75% (근로자) | 기준소득월액 41만~659만원 |
| 건강보험 | 3.595% (근로자) | 총 7.19%의 절반 |
| 장기요양 | 건강보험료의 13.14% | 보수 대비 0.4724% |
| 고용보험 | 0.9% (근로자) | 실업급여분 |
| 소득세율 | 6~45% 8구간 | 과세표준 1,400만/5,000만/8,800만… |
| 스마트스토어 | 주문관리 1.947~3.63% + 판매 1~3% | VAT 포함 표기 |
| 쿠팡 | 카테고리 4~10.9% | VAT 별도 → 1.1배 반영 |
| 인테리어 단가 | 공정별 범위 | 공개 견적 사례 기반 참고값 |

요율은 `index.html`의 `RATE`, `BRACKETS`, `CHANNELS`, `PROCS` 객체에 모여 있으니
제도가 바뀌면 그 값만 고치면 됩니다.

## 5. 수정·확장 아이디어

- 4번째 계산기 추가: `TABS` 배열, 탭 버튼, `<section class="panel">`, 계산 함수 4곳만 추가.
- 결과 이미지 저장(공유용 카드) 기능, 계산 결과 링크 공유(`#interior` 등)는 이미 동작합니다.
- GA4를 붙이려면 `</head>` 앞에 측정 스크립트 한 줄만 추가하세요.

## 6. 주의

계산 결과는 공개 자료를 기준으로 한 **참고용 추정치**입니다. 세금 신고·계약 전에는
전문가 확인을 권합니다. (사이트 하단에도 같은 문구가 들어 있습니다.)
