# 올인원 계산기 — 무료 웹툴 3종

인테리어 평당 견적 · 연봉/프리랜서 실수령액 · 스마트스토어·쿠팡 마진 계산기를 한 페이지에 담은
**단일 HTML 정적 사이트**입니다. 외부 CDN·프레임워크·서버가 필요 없습니다.

> **라이브 주소: https://yjw530530-collab.github.io/**
> GitHub Pages(저장소 `yjw530530-collab.github.io`, 브랜치 `main` / root)로 배포되어 있습니다.

```
webtool-site/
├── index.html   ← 사이트 전체 (CSS·JS 포함, 이 파일 하나로 동작)
├── og.png       ← 카톡·SNS 공유 썸네일 (1200×630)
├── robots.txt
├── sitemap.xml
└── README.md
```

## 1. 바로 열어보기

`index.html`을 더블클릭하면 브라우저에서 바로 열립니다(인터넷 없이도 계산 가능).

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
    kmong:    'https://kmong.com/@올인원리모델링',   // 크몽 전문가 페이지
    ebook:    'https://allinonemodeling.upaper.kr',  // 유페이퍼 작가 페이지
    coupang:  'https://partners.coupang.com/',       // ← 쿠팡파트너스 링크로 교체
    mdmarket: 'https://md-marketplace.com/'          // ← MDMarket 프롬프트 스토어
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
