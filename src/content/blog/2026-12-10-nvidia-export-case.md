---
title: "엔비디아 칩 우회 반출 의혹 — 11월 26일~12월 8일"
description: "젠슨 황 엔비디아 CEO는 1일(현지) 하원 비공개 청문회와 3일 상원 공개 청문회에 나왔고, 엔비디아는 4일 내부통제에 중대한 취약점이 있다며 분기보고서 제출을 미뤘다. 8일 미 법무부는 메가스피드 경로로 엔비디아 GPU가 든 서버를 중국에 빼돌리려 공모한 혐의로 기존 피고 2명에 1명을 더한 대체 기소장을 냈다. 그사이 엔비디아는 156.67달러에서 129.86달러로 17.1% 내렸다."
pubDate: 2026-12-10
tags: ["기획", "테크", "시장"]
searchTitle: "엔비디아 칩 중국 우회 반출 의혹 정리 — 젠슨 황 청문회·법무부 기소와 주가 | 견문록"
period: { from: 2026-11-26, to: 2026-12-08 }
highlights:
  - { label: "엔비디아 12/1→12/8(현지)", value: "−17.1%", note: "156.67 → 129.86달러, 5거래일 연속 하락" }
  - { label: "12/8(현지) 법무부 대체 기소 피고", value: "3명", note: "2명은 3월 기소, 1명 추가. 엔비디아는 피고 아님" }
  - { label: "코스피 11/25→12/8", value: "+13.4%", note: "4,697.51 → 5,328.41" }
---

## 먼저 요점만

1. **12월 첫 주 젠슨 황 엔비디아 CEO는 하원과 상원에 차례로 불려 나갔다.** 1일(현지) 하원 비공개 청문회 뒤 그레고리 믹스 하원 외교위 민주당 간사는 황 CEO가 선서하에 칩 일부의 중국 우회 반출을 인정했다고 밝혔고, 황 CEO는 회사가 수출통제법을 지켰고 고의로 반출하지 않았다고 주장한 것으로 전해졌다. 3일 상원 공개 청문회에서는 싱가포르 클라우드 업체 메가스피드가 칩을 중국으로 빼돌렸다고 믿지 않는다고 했다.
2. **4일(현지) 엔비디아는 재무보고 내부통제에 중대한 취약점이 있다며 분기보고서 제출을 미뤘고, 8일 미 법무부는 메가스피드 경로의 서버 반출 사건에 피고 1명을 더한 대체 기소장을 냈다.** 기소장의 피고는 개인 셋이고 엔비디아는 피고가 아니다. 엔비디아는 앞서 법무부 소환장을 증인 자격으로 받은 것으로 보도됐다.
3. **엔비디아 주가는 1일(현지) 156.67달러에서 8일 129.86달러로 17.1% 내렸다.** 반면 서울에서는 코스피가 11월 25일 4,697.51에서 12월 8일 5,328.41로 13.4% 올랐고, 기사들은 큰 움직임의 배경으로 증시안정펀드와 오픈AI 매출 보도를 들었다.

엔비디아 이사회는 11월 12일(현지) 황 CEO의 사임을, 23일 그의 복귀를 발표했고, 메가스피드와 황 CEO의 관계를 둘러싼 이사회 독립 조사는 끝까지 진행한다고 했다. 그 열하루는 1편 「[엔비디아 CEO 사임과 복귀](/jogan/feature/nvidia-ceo/)」에 있고, 이 글은 그 뒤 2주를 다룬다.

<figure class="chart">
  <svg viewBox="0 0 680 300" role="img" aria-label="엔비디아 종가(달러, 미국 현지 날짜). 11/25 149.30, 11/27 150.49, 11/30 152.55, 12/1 156.67, 12/2 151.72, 12/3 150.57, 12/4 138.81, 12/7 130.87, 12/8 129.86">
    <line class="grid" x1="52" y1="213.8" x2="662" y2="213.8"/>
    <text class="tick" x="44" y="217.8" text-anchor="end">130</text>
    <line class="grid" x1="52" y1="161.2" x2="662" y2="161.2"/>
    <text class="tick" x="44" y="165.2" text-anchor="end">140</text>
    <line class="grid" x1="52" y1="108.6" x2="662" y2="108.6"/>
    <text class="tick" x="44" y="112.6" text-anchor="end">150</text>
    <line class="grid" x1="52" y1="56.0" x2="662" y2="56.0"/>
    <text class="tick" x="44" y="60.0" text-anchor="end">160</text>
    <text class="tick" x="67.0" y="276" text-anchor="middle">11/25</text>
    <text class="tick" x="139.5" y="276" text-anchor="middle">11/27</text>
    <text class="tick" x="212.0" y="276" text-anchor="middle">11/30</text>
    <text class="tick" x="284.5" y="276" text-anchor="middle">12/1</text>
    <text class="tick" x="357.0" y="276" text-anchor="middle">12/2</text>
    <text class="tick" x="429.5" y="276" text-anchor="middle">12/3</text>
    <text class="tick" x="502.0" y="276" text-anchor="middle">12/4</text>
    <text class="tick" x="574.5" y="276" text-anchor="middle">12/7</text>
    <text class="tick" x="647.0" y="276" text-anchor="middle">12/8</text>
    <path class="line s1" d="M67.0 112.3 L139.5 106.0 L212.0 95.2 L284.5 73.5 L357.0 99.5 L429.5 105.6 L502.0 167.4 L574.5 209.2 L647.0 214.5"/>
    <g class="pt" data-tip="11/25 149.30"><circle class="hit" cx="67.0" cy="112.3" r="12"/><circle class="dot s1" cx="67.0" cy="112.3" r="4"/></g>
    <g class="pt" data-tip="11/27 150.49"><circle class="hit" cx="139.5" cy="106.0" r="12"/><circle class="dot s1" cx="139.5" cy="106.0" r="4"/></g>
    <g class="pt" data-tip="11/30 152.55"><circle class="hit" cx="212.0" cy="95.2" r="12"/><circle class="dot s1" cx="212.0" cy="95.2" r="4"/></g>
    <g class="pt" data-tip="12/1 156.67"><circle class="hit" cx="284.5" cy="73.5" r="12"/><circle class="dot s1" cx="284.5" cy="73.5" r="4"/></g>
    <text class="val" x="284.5" y="47.5" text-anchor="middle">156.67</text>
    <text class="note" x="284.5" y="62.5" text-anchor="middle">하원 비공개 청문회</text>
    <g class="pt" data-tip="12/2 151.72"><circle class="hit" cx="357.0" cy="99.5" r="12"/><circle class="dot s1" cx="357.0" cy="99.5" r="4"/></g>
    <g class="pt" data-tip="12/3 150.57"><circle class="hit" cx="429.5" cy="105.6" r="12"/><circle class="dot s1" cx="429.5" cy="105.6" r="4"/></g>
    <text class="val" x="429.5" y="79.6" text-anchor="middle">150.57</text>
    <text class="note" x="429.5" y="94.6" text-anchor="middle">상원 청문회</text>
    <g class="pt" data-tip="12/4 138.81"><circle class="hit" cx="502.0" cy="167.4" r="12"/><circle class="dot s1" cx="502.0" cy="167.4" r="4"/></g>
    <text class="val" x="502.0" y="188.4" text-anchor="middle">138.81</text>
    <text class="note" x="502.0" y="203.4" text-anchor="middle">10-Q 제출 연기</text>
    <g class="pt" data-tip="12/7 130.87"><circle class="hit" cx="574.5" cy="209.2" r="12"/><circle class="dot s1" cx="574.5" cy="209.2" r="4"/></g>
    <g class="pt" data-tip="12/8 129.86"><circle class="hit" cx="647.0" cy="214.5" r="12"/><circle class="dot s1" cx="647.0" cy="214.5" r="4"/></g>
    <text class="val" x="647.0" y="235.5" text-anchor="end">129.86</text>
    <text class="note" x="647.0" y="250.5" text-anchor="end">법무부 기소</text>
  </svg>
  <figcaption>엔비디아 종가(달러, 미국 현지 날짜, 26일은 추수감사절 휴장). 하원 비공개 청문회 날인 1일 156.67달러가 이 기간 가장 높았고, 2일부터 8일까지 5거래일 내리 내렸다. 4일 하락은 제출 연기 통지 전 정규장에서 나왔다. 출처: 아래 표의 마감 기사.</figcaption>
</figure>

## 날짜별 경과

| 날짜(현지) | 무슨 일 | 근거 |
|---|---|---|
| 12/1 | 황 CEO, 하원 외교위·중국특위 비공개 청문회(약 12시간). 믹스 간사 "칩 일부 우회 반출 인정" | [연합뉴스](https://www.koreatimes.com/article/11633675) |
| 12/2 | 법무부가 엔비디아에 증인 자격으로 소환장을 보냈다는 보도. 블랜치 법무장관 "협조적" | [ABC](https://abc11.com/story/nvidia-subpoenaed-justice-department-part-investigation-alleged-china-ai-chip-smuggling-sources/20110613/) |
| 12/3 | 황 CEO, 상원 은행위원회 공개 청문회. 같은 날 엔비디아는 2026 회계연도 내부통제 결론을 더는 믿어선 안 된다고 판단 | [CBS](https://www.cbsnews.com/news/nvidia-jensen-huang-senate-hearing-takeaways/), [SEC 통지](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm) |
| 12/4 | 엔비디아, 내부통제 중대한 취약점을 들어 분기보고서(10-Q) 제출 연기 통지 | [SEC 통지](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm) |
| 12/7 | 하원 두 위원회, 테터 법무총괄 비공개 면담 녹취록 183쪽 공개 | [알자지라](https://www.aljazeera.com/news/2026/12/8/us-lawmakers-release-transcript-of-talk-with-nvidias-top-lawyer-tim-teter) |
| 12/8 | 법무부, 메가스피드 경로 서버 반출 사건 대체 기소(3월 기소된 2명에 1명 추가) | [미 법무부](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china) |

## 의회 청문회

**1일(현지) 하원 외교위원회·중국특별위원회 비공개 청문회는 약 12시간 이어졌다.** 미주한국일보가 실은 [연합뉴스](https://www.koreatimes.com/article/11633675) 기사로 청문회 뒤 믹스 간사는 황 CEO가 선서하에 엔비디아 반도체 일부가 중국으로 우회 반출됐다는 사실을 이제는 인정한다고 밝혔다며, 앞서 부인한 발언과 다르다고 했다. 반면 황 CEO는 회사가 미국의 모든 수출통제법을 지켰고 고성능 칩을 고의로 우회 반출하지 않았다고 주장한 것으로 전해졌고, 유출된 제품이 반드시 엔비디아 제품은 아닐 수 있다고도 했다.

같은 기사에서 브라이언 매스트 외교위원장은 증언에서 가장 많이 나온 말이 "기억나지 않는다"나 "모른다"였다고 했고, 존 물레나르 중국특위 위원장은 메가스피드가 엔비디아의 거래 금지 목록에 오른 것을 언제 알았는지에 관한 황 CEO의 발언을 "신빙성이 없다고 본다"고 했다. 황 CEO는 미리 낸 진술에서 엔비디아가 "complied with all applicable export control and national security laws"(적용되는 모든 수출통제·국가안보 법을 지켰다)라고 했다([ABC](https://abc11.com/story/nvidia-subpoenaed-justice-department-part-investigation-alleged-china-ai-chip-smuggling-sources/20110613/)).

이튿날인 2일에는 엔비디아가 최근 몇 주 사이 칩 밀반출 수사와 관련해 법무부 소환장을 받았다는 보도가 나왔다. 블룸버그가 처음 보도하고 [ABC](https://abc11.com/story/nvidia-subpoenaed-justice-department-part-investigation-alleged-china-ai-chip-smuggling-sources/20110613/)가 따로 확인한 바로 엔비디아는 수사 대상이 아니라 증인으로 소환장을 받았다. 토드 블랜치 법무장관은 그날 폭스뉴스 인터뷰에서 회사가 "cooperative"(협조적)이라며, 소환장은 회사가 관련 정보를 갖고 있을 수 있다는 뜻일 뿐이라고 했다. 엔비디아 대변인은 "We cooperate with all government requests for information"(정부의 모든 정보 요청에 협조한다)이라고 했다.

**3일(현지) 상원 은행위원회 공개 청문회에서 황 CEO는 메가스피드가 칩을 중국으로 빼돌렸다고 믿지 않는다고 했다.** 청문회에 앞서 공개된 서면 증언에서 그는 엔비디아가 칩을 중국으로 빼돌리거나 빼돌릴 것으로 믿은 고객에게 규제 대상 칩을 판 적이 없다고 했다([CNBC](https://www.cnbc.com/2026/12/03/jensen-huang-nvidia-congress-testimony.html)). [CBS](https://www.cbsnews.com/news/nvidia-jensen-huang-senate-hearing-takeaways/)가 전한 청문회에서는 엔비디아 칩이 든 컴퓨터가 중국으로 밀반입되고 있다고 밝히면서, 그 책임을 "customers' customers' customers"(고객의 고객의 고객) 아래에 있는 회사들에 돌렸다. 같은 기사로 황 CEO는 2025년 팀 테터 법무총괄에게서 직원들이 메가스피드 데이터센터를 다녀온 뒤 이 회사를 판매 금지 목록에 올렸다는 말을 들었다고 증언했다.

의원들은 그 답을 받아들이지 않았다. [서울경제](https://m.sedaily.com/article/20122623)는 여야 의원들이 황 CEO의 말을 믿지 못하겠다며 비판했다고 전했고, CBS 기사로 엘리자베스 워런 상원의원은 황 CEO가 이 문제로 대중과 연방정부, 투자자에게 거짓말을 한 것으로 보인다고 했다. 청문회 뒤 엔비디아는 성명에서 황 CEO가 이날 수출통제법 준수와 새 안보 조치를 분명히 밝혔다고 했다.

**7일(현지) 매스트·물레나르 두 위원장은 테터 법무총괄과 지난주 가진 비공개 면담의 녹취록 183쪽을 공개했다.** [알자지라](https://www.aljazeera.com/news/2026/12/8/us-lawmakers-release-transcript-of-talk-with-nvidias-top-lawyer-tim-teter)가 전한 녹취록에서 테터는 2023년 메가스피드를 고객으로 받을 때 실사에서 "did not find any red flags"(경고 신호를 찾지 못했다)라고 했다. 그는 말레이시아 현장 점검에서 문제가 나온 뒤 2025년 10월 메가스피드를 차단했다고 했고, 같은 기사는 이 조치가 미 정부에 통보되지 않았다고 전했다. 메가스피드가 칩을 빼돌렸는지는 지금도 알지 못한다고도 했다.

## 분기보고서 제출 연기

**엔비디아는 4일(현지) 미 증권거래위원회(SEC)에 10월 25일로 끝난 분기의 보고서를 기한 안에 내지 못한다고 통지했다.** [제출 연기 통지](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)에 적힌 까닭은 셋이다. 11월 8일 이사회가 시작한 황 CEO 독립 조사, 그 과정에서 확인한 재무보고 내부통제의 중대한 취약점, 그리고 추가 검토다. 통지가 정의한 중대한 취약점은 재무제표의 중요한 오류를 제때 막거나 찾아내지 못할 가능성이 합리적으로 있는 통제 결함이다. 조사 범위는 황 CEO와 메가스피드 전 임원의 관계가 미국 법이나 회사 정책을 어겼는지, 황 CEO와 다른 전직 임원의 사내 정책 위반 의혹, 수출통제 위반 가능성까지다.

같은 통지는 중대한 취약점을 두 갈래로 적었다. 하나는 "senior management failed to set an appropriate tone at the top"(고위 경영진이 위에서부터 적절한 기조를 세우지 못했다)이고 고위 경영진이 윤리강령과 이해충돌 정책대로 관계를 알리지 않았다는 것이다. 다른 하나는 그 관계 정보가 재무보고 담당자와 공시위원회에 제때 닿지 않았고, 전직 임원에 관한 내부 제보가 위로 올라가지 않았다는 것이다. 회사는 이 취약점으로 이미 낸 재무제표가 틀리지는 않았다고 했다.

다만 지난 판단은 거둬들였다. 3일 감사위원회와 논의한 끝에 엔비디아는 2026 회계연도 연차보고서(10-K)의 내부통제 유효성 결론과 이에 대한 회계법인 PwC의 감사의견을 더는 믿어선 안 된다고 판단했다. 연차보고서와 4월·7월로 끝난 분기보고서의 공시통제 결론도 같다. 통지는 또 대만의 통제 품목 선적 일부가 미국 규정에 맞는지 다시 평가하고 있고, 최근 의회 청문회 뒤 공시 내용을 검토하고 있다고 적었다. 서명은 콜레트 크레스 최고재무책임자(CFO)가 했다.

엔비디아는 연장 기간 안에 보고서를 내겠다고 했고, [Stock Analysis](https://stockanalysis.com/news/nvidia-delays-10-q-material-weaknesses/)가 전한 그 시한은 9일(현지)이다. 같은 기사로 이날 정규장 7.8% 하락은 통지가 나오기 전이었고, 시간외 거래에서 2.7% 더 내렸다. [한국경제](https://hankyung.com/article/2026120509717)는 세마포가 소식통을 인용해 제출이 늦어질 것이라고 보도한 데다 전날 청문회가 겹쳐 주가가 내렸다고 적었다. 엔비디아는 시한 날인 9일(현지) 장 마감 뒤 재무제표를 고치지 않은 분기보고서를 냈다([12월 10일 일일](/jogan/daily/2026-12-10/#market)).

## 법무부 추가 기소

**미 법무부는 8일(현지) 메가스피드와 그 고객을 위해 엔비디아 GPU가 든 서버를 중국으로 빼돌리려 공모한 혐의로 3명을 피고로 한 대체 기소장을 공개했다.** [법무부 보도자료](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china)에 따르면 뉴욕 남부지검의 대체 기소장에 오른 사람은 미국 서버 제조사 공동창업자로 이사와 사업개발 수석부사장을 지낸 미국 국적의 야이샨 '월리' 랴오, 같은 회사 대만 사무소장을 지낸 대만 국적의 루이창 '스티븐' 창, 여러 회사를 운영하는 중국 국적의 슈웨이 '샘' 샤오다. 셋은 저마다 수출통제개혁법 위반 공모, 밀수 공모, 미국 정부 기망 공모 혐의를 받는다.

랴오와 창은 지난 3월 같은 지검에서 엔비디아 GPU가 든 25억 달러가 넘는 서버를 중국으로 빼돌린 혐의로 이미 기소됐고, 이번 기소장은 샤오와 메가스피드 쪽 거래를 더했다. 기소장에 적힌 혐의 사실은 샤오가 싱가포르 업체 메가스피드와 일하며 메가스피드와 그 고객의 서버 구매 자금을 댔고, 랴오가 브로커에게 메가스피드 몫으로 엔비디아 GPU 서버 1,000대 넘게, 이어 샤오의 고객 몫으로 1,000대를 더 주문하게 했다는 것이다. 법무부는 고객 가운데 중국군과 연결된 기업도 있었다고 주장했다.

법무부는 랴오는 재판을 기다리고 있고 창과 샤오는 도피 중이라고 밝혔으며, 3월 함께 기소된 브로커 한 명은 수출통제법 위반 공모에 유죄를 인정했다. 보도자료는 기소장이 "merely an accusation"(혐의 제기일 뿐)이며 피고인은 유죄가 입증될 때까지 무죄로 추정된다고 적었다. [CBS](https://cbsnews.com/news/chinese-executive-indictment-megaspeed-diverting-chips-china)는 랴오가 무죄를 주장했다고 전했고, 창과 샤오 쪽 입장은 확인되지 않았다.

엔비디아는 이 기소장의 피고가 아니다. 보도자료에서 엔비디아는 서버에 든 GPU를 만든 회사로만 나오고, CBS 기사로 엔비디아 대변인은 이 사안에서 미 정부와 수사 당국에 협조하고 있다고 했으며 메가스피드는 잘못을 부인해 왔다. 기소장이 이름을 밝히지 않은 제조사가 자신이라고 밝힌 [슈퍼마이크로](https://fortune.com/2026/12/08/doj-charges-chinese-tech-executives-in-nvidia-chip-smuggling-scheme-involving-megaspeed)는 메가스피드를 2025년 2월에 차단했고 메가스피드가 자사 고객이나 최종 사용자였던 적이 없으며, 회사는 수사 대상이 아니었다고 했다. 법무부 보도자료에서 하워드 러트닉 상무장관은 상무부 산업안보국(BIS) 수사관들이 단서를 따라 이 사건을 조사했다고 했다.

## 엔비디아 주가와 코스피

**엔비디아는 하원 청문회 날인 1일(현지) 2.70% 올라 156.67달러로 이 기간 가장 높았다가, 2일부터 8일까지 5거래일 내리 내렸다.** 1일 상승의 배경으로 [MTN](https://news.mtn.co.kr/article/2026120206131727634)은 트럼프 대통령이 연방정부의 엔비디아 지분 인수 방안을 언급했다는 세마포 보도를 들었고, 이에 대한 백악관과 엔비디아의 입장은 확인되지 않았다. 2일 하락은 하원 외교위가 전한 황 CEO의 답변과 블룸버그의 소환장 보도가 부담이 됐다고 [연합뉴스](https://www.koreancenter.or.kr/news/articleView.html?idxno=1448652)가 전했다.

상원 청문회 날인 3일에는 필라델피아 반도체지수가 3.90% 오르는 사이 엔비디아는 0.76% 내렸다([서울경제](https://m.sedaily.com/article/20122623)). 가장 크게 내린 날은 제출 연기를 통지한 4일(-7.8%)과 다음 거래일 7일(-5.72%)로, [뉴스핌](https://www.newspim.com/news/view/20261208000027)은 7일 하락을 10-Q 제출 연기와 내부통제 결함 인정에 이은 이틀 연속 급락으로 전했다. 8일 129.86달러는 1편 기간의 저점인 11월 20일 125.53달러보다는 높다.

| 날짜(현지) | 엔비디아 종가 | 등락 |
|---|---|---|
| 11/25 | 149.30달러 | -3.91% |
| 11/27 | 150.49달러 | +0.80% |
| 11/30 | 152.55달러 | +1.37% |
| 12/1 | 156.67달러 | +2.70% |
| 12/2 | 151.72달러 | -3.16% |
| 12/3 | 150.57달러 | -0.76% |
| 12/4 | 138.81달러 | -7.8% |
| 12/7 | 130.87달러 | -5.72% |
| 12/8 | 129.86달러 | -0.77% |

*미국 현지 날짜, 전 거래일 종가 대비. 26일은 추수감사절 휴장, 27일은 단축장. 25일 [heygotrade](https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-november-26-2026/), 27일 [파이낸셜뉴스](https://www.fnnews.com/news/202611280329020279), 30일 [heygotrade](https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-1-2026/), 1일 [heygotrade](https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-2-2026/), 2일 [heygotrade](https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-3-2026/), 3일 [heygotrade](https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-4-2026/), 4일 [한국경제](https://hankyung.com/article/2026120509717), 7일 [heygotrade](https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-8-2026/), 8일 [heygotrade](https://www.heygotrade.com/en/news/nvidia-nvda-stock-news-december-9-2026/).*

**서울은 같은 기간 반대로 움직였다.** [한국은행 ECOS](https://ecos.bok.or.kr/api/StatisticSearch/sample/json/kr/1/10/802Y001/D/20261125/20261208/0001000) 종가로 코스피는 11월 25일 4,697.51에서 12월 3일 5,518.27까지 6거래일 내리 올랐고, 4일 5.01% 내린 뒤 8일 5,328.41로 마쳤다. 30일 6.21% 오른 날의 배경으로 [비즈니스코리아](https://www.businesskorea.co.kr/news/articleView.html?idxno=282528)는 27일(현지) 뉴욕 기술주 반등, 증시안정펀드 출자금 납입, 모건스탠리캐피털인터내셔널(MSCI) 지수 변경에 따른 자금 이동을 들었다. 4일 급락은 오픈AI 매출 성장 둔화를 다룬 월스트리트저널 보도가 배경으로 지목된다고 [뉴스핌](https://www.newspim.com/news/view/20261204000949)이 적었다.

엔비디아가 크게 내린 날 밤을 받은 서울 장도 크게 흔들리지 않았다. 4일(현지) 7.8% 하락 뒤 열린 7일 서울에서 삼성전자는 1.75%, SK하이닉스는 1.52% 내렸고 [글로벌이코노믹](https://www.g-enews.com/article/Economy/2026/12/202612071544593686923c501012_1)은 하락 요인으로 수급 이탈을 꼽았다. 7일(현지) 5.72% 하락 뒤인 8일에는 삼성전자가 0.81%, SK하이닉스가 2.92% 올랐고, [같은 매체](https://www.g-enews.com/article/Economy/2026/12/202612081547031135923c501012_1)는 2차전지 대형주로 몰린 매수세가 지수 반등을 이끌었다고 전했다.

| 날짜 | 코스피 | 등락 | 삼성전자 | SK하이닉스 |
|---|---|---|---|---|
| 11/25 | 4,697.51 | -6.16% | 17만 700원 (-9.87%) | 103만 원 (-11.05%) |
| 12/3 | 5,518.27 | +3.17% | 20만 1,000원 (+2.8%) | 133만 7,000원 (+3.6%) |
| 12/4 | 5,241.55 | -5.01% | 18만 8,800원 (-6.07%) | 125만 3,000원 (-6.28%) |
| 12/7 | 5,223.94 | -0.34% | 18만 5,500원 (-1.75%) | 123만 4,000원 (-1.52%) |
| 12/8 | 5,328.41 | +2.00% | 18만 7,000원 (+0.81%) | 127만 원 (+2.92%) |

*종가, 전 거래일 대비. 코스피는 [한국은행 ECOS](https://ecos.bok.or.kr/api/StatisticSearch/sample/json/kr/1/10/802Y001/D/20261125/20261208/0001000). 종목은 11/25 [비즈니스코리아](https://www.businesskorea.co.kr/news/articleView.html?idxno=282198), 12/3 [코리아리포트](https://www.koreareport.co.kr/news/articleView.html?idxno=55505), 12/4 [서울신문](https://www.seoul.co.kr/news/economy/securities/2026/12/04/20261204500201), 12/7 [글로벌이코노믹](https://www.g-enews.com/article/Economy/2026/12/202612071544593686923c501012_1), 12/8 [글로벌이코노믹](https://www.g-enews.com/article/Economy/2026/12/202612081547031135923c501012_1).*

**해설:** 1편 기간에 서울이 크게 움직인 날은 대부분 전날 밤 엔비디아와 반도체지수를 받은 날이었다. 이번 2주에는 엔비디아가 7.8%, 5.72% 내린 밤 뒤에도 삼성전자·SK하이닉스는 1%대로 내리거나 올랐고, 기사들이 든 서울의 큰 움직임 배경은 증시안정펀드와 오픈AI 보도였다. 같은 기간 기사들이 든 엔비디아 하락 배경은 청문회, 소환장 보도, 제출 연기처럼 이 회사에 한정된 소식이었다.

## 다음에 볼 것

- **10일 하원 정보위원회 청문회와 17일 러트닉 상무장관 청문회에서 메가스피드 차단 경위가 어떻게 나오는지.**
  황 CEO는 10일(현지) 하원 정보위원회 기밀 청문회에 나오고([뉴스핌](https://www.newspim.com/news/view/20261208000027)), 러트닉 장관은 17일 공개 청문회에 나올 예정이다([CBS](https://cbsnews.com/news/chinese-executive-indictment-megaspeed-diverting-chips-china)). 테터 법무총괄은 2025년 10월 메가스피드를 차단했다고 했고, 이 조치는 미 정부에 통보되지 않았다([알자지라](https://www.aljazeera.com/news/2026/12/8/us-lawmakers-release-transcript-of-talk-with-nvidias-top-lawyer-tim-teter)).
  10일 뒤 위원회가 무엇을 공개하는지, 17일 상무부가 메가스피드를 언제 알았고 어떻게 다뤘는지에 관한 문답이 기록으로 남는지 본다.
  17일 문답이 기록으로 남으면 엔비디아가 메가스피드를 차단한 시점과 상무부가 이 회사를 다룬 경위를 나란히 견줄 수 있고, 청문회가 미뤄지면 차단 경위는 테터의 녹취록 진술로만 남는다.
- **법무부 사건의 피고가 늘어나는지.**
  8일 대체 기소장의 피고는 랴오·창·샤오 개인 셋이고 메가스피드와 엔비디아는 피고가 아니다([미 법무부](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china)). 엔비디아는 증인 자격으로 소환장을 받았고 블랜치 법무장관은 회사가 협조적이라고 했다([ABC](https://abc11.com/story/nvidia-subpoenaed-justice-department-part-investigation-alleged-china-ai-chip-smuggling-sources/20110613/)).
  법무부 발표나 뉴욕 남부지법 기록에 새 피고나 기소장 변경이 나오는지, 도피 중인 창과 샤오가 법정에 서는지 본다.
  새 피고가 없으면 사건은 지금의 세 개인을 상대로 이어지고, 회사가 피고에 오르면 혐의 제기가 개인을 넘어 기업으로 넓어진 것이다. 어느 쪽이든 유무죄는 재판에서 가려진다.

## 출처

- 미 증권거래위원회: [엔비디아 분기보고서 제출 연기 통지(NT 10-Q, 12월 4일)](https://www.sec.gov/Archives/edgar/data/1045810/000104581026000095/q3fy27nt10-q.htm)
- 미 법무부: [대체 기소 보도자료(12월 8일)](https://www.justice.gov/opa/pr/three-defendants-charged-superseding-indictment-conspiring-divert-us-technology-china)
- 의회: [연합뉴스(하원 비공개 청문회)](https://www.koreatimes.com/article/11633675), [CNBC(서면 증언)](https://www.cnbc.com/2026/12/03/jensen-huang-nvidia-congress-testimony.html), [CBS(상원 청문회)](https://www.cbsnews.com/news/nvidia-jensen-huang-senate-hearing-takeaways/), [알자지라(테터 녹취록)](https://www.aljazeera.com/news/2026/12/8/us-lawmakers-release-transcript-of-talk-with-nvidias-top-lawyer-tim-teter)
- 수사: [ABC(소환장)](https://abc11.com/story/nvidia-subpoenaed-justice-department-part-investigation-alleged-china-ai-chip-smuggling-sources/20110613/), [CBS(기소)](https://cbsnews.com/news/chinese-executive-indictment-megaspeed-diverting-chips-china), [Fortune(기소·슈퍼마이크로 입장)](https://fortune.com/2026/12/08/doj-charges-chinese-tech-executives-in-nvidia-chip-smuggling-scheme-involving-megaspeed)
- 시세: [한국은행 ECOS(코스피)](https://ecos.bok.or.kr/api/StatisticSearch/sample/json/kr/1/10/802Y001/D/20261125/20261208/0001000), 엔비디아와 종목 종가는 각 표 아래 기사
