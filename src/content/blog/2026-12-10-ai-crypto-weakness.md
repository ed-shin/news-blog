---
title: "AI와 공개키 암호 약점 논란 — 11월 30일~12월 8일"
description: "미 국가안보국(NSA)은 2일(현지) AI 회사들이 지금 쓰는 일부 암호의 보안에 영향을 주는 발견을 알려 왔다며 양자내성암호 전환을 즉시 앞당기라고 권고했고, 5일 Anthropic과 OpenAI는 각자 인터넷 암호 일부에서 수학적 약점을 찾았다고 함께 밝혔다. 어떤 암호인지는 어느 공식 발표에도 없고, 그사이 비트코인은 5일 40,906.74달러까지 내렸다. 정부와 회사가 밝힌 것, 전문가의 해석, 아직 공개되지 않은 것을 날짜순으로 나눠 적는다."
pubDate: 2026-12-10
updatedDate: 2026-12-10
corrections:
  - date: 2026-12-10
    text: "2일 양자내성 전환 공동성명을 낸 회사를 메타를 넣어 9곳으로 썼으나, 2일 발표 때 서명사는 8곳이었고 메타는 그 뒤 성명 페이지에 더해졌다. 8곳으로 고치고 메타가 더해진 사실을 따로 적었다."
tags: ["기획", "테크", "시장"]
searchTitle: "AI 암호 약점 논란 정리 — NSA 권고, 타원곡선 P-256, 비트코인 급락 | 견문록"
period: { from: 2026-11-30, to: 2026-12-08 }
highlights:
  - { label: "비트코인 12/3(현지) 장중", value: "−14% 넘게", note: "5만 달러 초반, 2024년 8월 이후 최저" }
  - { label: "비트코인 12/5 저점", value: "$40,906.74", note: "2024년 1월 이후 최저, Coin Metrics" }
  - { label: "크롬 P-256 인증기관 키 신뢰 중단", value: "2027. 3. 15", note: "구글 12월 3일(현지) 발표" }
---

## 먼저 요점만

1. **미 국가안보국(NSA)이 2일(현지) AI 회사들이 지금 쓰는 일부 암호의 보안에 영향을 주는 발견을 정부에 알려 왔다고 밝혔다.** NSA는 그러면서 양자내성암호 전환을 즉시 앞당기라고 권고했지만, 같은 날 NSA·사이버보안·인프라보안국(CISA)·백악관 국가사이버국장실은 즉각적이고 광범위한 위협은 아니라고 평가했다. 어떤 암호인지는 밝히지 않았다.
2. **사흘 뒤인 5일 Anthropic과 OpenAI가 그 발견의 당사자로 나섰다.** 두 회사는 미공개 모델을 시험하던 연구진이 각자 인터넷 암호 일부에서 수학적 약점을 찾았고 NIST 양자내성 표준에는 영향이 없다고 함께 밝혔지만, 어떤 암호인지와 방법은 공개하지 않았다. 7일(현지) 뉴욕타임스는 익명 소식통을 들어 타원곡선 암호라고 보도했고, 두 회사는 이를 확인하지 않았다.
3. **비트코인은 3일(현지) 장중 14% 넘게 떨어졌고 5일 40,906.74달러까지 내려 2024년 1월 이후 가장 낮았다.** 그러나 비트코인 서명에 쓰는 곡선(secp256k1)이 영향을 받는다고 밝힌 공식 발표는 없다. 정부 기관과 두 회사 모두 약점이 있는 곡선의 이름을 아직 내놓지 않았다.

## 날짜별 경과

| 날짜(현지) | 무슨 일 | 근거 |
|---|---|---|
| 11/30 | CIRG, Anthropic의 격자 암호 결과가 현재 NIST 표준을 깨는 데는 크게 못 미친다고 평가. 같은 날 디인포메이션, OpenAI의 암호 연구 중단 보도 | [CIRG](https://cirg.org/statements/1/), [The Block](https://www.theblock.co/news/regulation/2026-12-06-nsa-weighs-restrictions-on-ai-powered-cryptography-research-as-google-openai-and-anthropic-pause-work-reuters-450823) |
| 12/2 | NSA 양자내성암호 전환 권고, NSA·CISA·국가사이버국장실 공동 성명, 8개 회사 지지 성명. 발소르다, 256비트 타원곡선이 약해졌을 가능성 제기 | [Breaking Defense](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/), [CISA](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), [OpenAI 게시 성명](https://openai.com/index/joint-statement-post-quantum-cryptography/), [발소르다](https://words.filippo.io/nsa-advisory/) |
| 12/3 | NIST 성명. 구글, 크롬의 P-256 인증기관 키 신뢰 중단 일정 발표. 클라우드플레어 전환 목표 2027년으로. OpenSSH 소스에 기본 키를 P-384로 바꾸는 커밋. 슈나이어 글. 비트코인 장중 14% 넘게 하락 | [NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), [구글](https://blog.google/security/keeping-https-connections-safe-in-chrome/), [클라우드플레어](https://blog.cloudflare.com/project-quantum-leap/), [GitHub](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8), [슈나이어](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html), [서울경제](https://m.sedaily.com/article/20122623) |
| 12/4 | 비트코인 2024년 8월 이후 처음 5만 달러 아래 | [스트레이트뉴스](https://www.straightnews.co.kr/news/articleView.html?idxno=317008) |
| 12/5 | Anthropic·OpenAI 공동성명. 비트코인 저점 40,906.74달러. 수학자 존 D. 쿡, 타원곡선 보안이 낮아졌다는 추측 소개 | [공동성명](https://www.anthropic.com/news/joint-statement-cryptography), [CNBC](https://www.cnbc.com/2026/12/05/bitcoin-ai-encryption-quantum-risk.html), [쿡](https://www.johndcook.com/blog/2026/12/05/dlp-attack/) |
| 12/6 | 로이터, NSA가 AI 회사의 암호 연구 제한을 검토한다고 보도 | [The Block](https://www.theblock.co/news/regulation/2026-12-06-nsa-weighs-restrictions-on-ai-powered-cryptography-research-as-google-openai-and-anthropic-pause-work-reuters-450823) |
| 12/7 | 뉴욕타임스, 두 회사의 발견이 타원곡선 암호에 관한 것이라고 보도 | [필라델피아 인콰이어러](https://www.inquirer.com/news/nation-world/ai-national-security-break-encryption-elliptic-curve-cryptography-anthropic-openai-china-20261208.html), [The Block](https://theblock.co/news/web3/2026-12-08-anthropic-openai-weakness-elliptic-curve-cryptography-nyt-451185) |
| 12/8 | NSA, "기술 발전을 늦추고 있지 않다"는 입장 | [UPI](https://www.upi.com/Top_News/US/2026/12/08/nsa-ai-foreign-intelligence-threats/8281796756428) |

## 정부 발표와 두 회사의 공동성명

**2일(현지) NSA는 국가안보시스템을 운영하는 기관과 계약업체에 양자내성암호(PQC, 양자 컴퓨터로도 풀기 어렵게 만든 새 암호) 전환을 즉시 앞당기라("immediately accelerate")고 권고했다.** [Breaking Defense](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/)가 전한 권고문은 그 까닭으로 최첨단 AI 회사들이 지금 쓰는 일부 암호 체계의 보안에 영향을 주는 최근 발견을 정부에 책임 있게 알려 왔다는 점을 들었다. 권고문은 AI를 "SI"로 적었는데, 행정부가 AI 대신 쓰는 말이라고 기사가 풀었다.

[코인데스크](https://www.coindesk.com/tech/2026/12/03/u-s-says-ai-discoveries-affect-cryptography-in-use-is-bitcoin-s-math-at-risk)가 전한 대로 NSA는 경고가 타원곡선에 관한 것인지 밝히지 않았고, 권고문에는 회사 이름도 없었다. 다만 [벤처비트](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers)가 전한 NSA의 점검 지침은 시스템이 쓰는 알고리즘을 기록하며 P-384·P-521이 아닌 타원곡선을 짚어 두라고 했고, 인프라를 올릴 때 최상위 인증서(루트)가 3072비트 RSA나 P-384를 쓰는지 확인하라고 했다. 타원곡선 암호와 RSA는 지금 인터넷 연결과 전자서명에 널리 쓰는 공개키 암호이고, P-256·P-384는 NIST가 정한 타원곡선의 이름이다.

같은 날 NSA·CISA·국가사이버국장실은 [공동 성명](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities)에서 미국 회사의 최첨단 모델이 오래 풀리지 않던 수학 문제 일부를 풀었고 이것이 암호 체계에 영향을 준다고 적었다. 이어 회사들과 협의한 현재 평가로는 최근 AI 발전이 "do not present an immediate and widespread threat"(즉각적이고 광범위한 위협은 아니다)라고 했다.

이튿날인 3일 [NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)는 Anthropic과 NSA의 최근 보고를 들며 자기 양자내성 표준의 안전성을 여전히 확신한다고 밝혔다. 동시에 조직들이 양자내성암호 전환을 공격적으로 앞당겨야 한다고 했고, 양자 컴퓨터에 취약한 기존 알고리즘의 폐기 일정을 더 공격적으로 고쳐 곧 내겠다고 했다. 어느 알고리즘인지와 날짜는 적지 않았다.

**5일 Anthropic과 OpenAI는 공동성명을 내고 그 발견의 당사자임을 밝혔다.** [공동성명](https://www.anthropic.com/news/joint-statement-cryptography)에 따르면 두 회사 연구진은 최근 몇 달 미공개 모델을 시험하다 각자 인터넷을 지키는 암호 일부에서 약점을 찾았고, 두 회사는 약점이 "in the underlying mathematics and have always existed"(바탕이 되는 수학에 있고 늘 존재했다)라고 했다. 또 NIST 양자내성 표준에는 영향이 없고 당장 대중에 대한 위협도 아니라고 했다.

[같은 성명](https://www.anthropic.com/news/joint-statement-cryptography)에서 두 회사는 약점을 미 정부에 바로 알렸고, 정부가 2일 발표에서 이를 언급했다고 했다. 두 회사는 자사 시스템의 양자내성 전환을 몇 년 뒤에서 2027년 상반기로 앞당기고 핵심 시스템은 더 일찍 마치겠다고 했다. 반면 어떤 암호인지, 발견 방법과 정확한 발견 시점은 공개하지 않는다고 했다. 또 이 약점이 11월 30일 암호 사고 검토 그룹([CIRG](https://cirg.org/statements/1/))이 평가한 격자 암호 연구 결과와는 관련이 없다고 했는데, CIRG는 그 결과가 NIST 양자내성 표준을 깨는 데 크게 못 미친다고 봤다. 두 회사는 상용·내부 모델이 널리 쓰는 암호에 대한 새 공격을 돕지 못하게 안전장치를 늘리겠다고 했다.

**7일(현지) 뉴욕타임스는 두 회사의 발견이 타원곡선 암호에 대한 심각한 수학적 공격과 관련돼 있다고 보도했다.** NYT 기사를 실은 [필라델피아 인콰이어러](https://www.inquirer.com/news/nation-world/ai-national-security-break-encryption-elliptic-curve-cryptography-anthropic-openai-china-20261208.html)에 따르면, 사정을 아는 사람들은 이 약점이 이론에 그치지 않고 양자 컴퓨터 없이도 공격할 수 있다고 했다. 다만 그중 1명은 더 약한 형태의 타원곡선 암호에만 해당하는 것으로 보인다고 했고, 기사는 약점이 얼마나 심각한지는 알 수 없었다고 적었다.

같은 기사는 Anthropic이 10월에 약점을 처음 찾았고 OpenAI가 11월에 대체로 같은 결과를 재현했다고 소식통을 들어 전했다. 기사는 어느 곡선인지 이름을 적지 않았고, 두 회사는 NYT의 질의에 5일 공동성명을 가리켰을 뿐 타원곡선이라는 내용은 확인하지 않았다. [The Block](https://theblock.co/news/web3/2026-12-08-anthropic-openai-weakness-elliptic-curve-cryptography-nyt-451185)은 이 NYT 보도가 7일(현지) 나왔다고 전했다.

### 연구 제한 논의

**6일 로이터는 NSA가 AI 회사의 암호 연구를 제한하는 방안을 검토한다고 보도했다.** 로이터를 옮긴 [The Block](https://www.theblock.co/news/regulation/2026-12-06-nsa-weighs-restrictions-on-ai-powered-cryptography-research-as-google-openai-and-anthropic-pause-work-reuters-450823)이 전한 익명 소식통 2명의 말로는 NSA가 연구 인력의 정부 보안 인가, 상용 AI가 암호 약점을 찾는 능력의 제한, AI를 쓴 암호 해독 성과의 우선 열람을 회사들에 제시했다. 로이터는 이것이 정식 요건이 될지는 알 수 없다고 했다.

같은 보도로 구글·OpenAI·Anthropic은 NSA의 요청으로 관련 연구를 이미 멈췄다. 소식통들은 구글이 11월에 연구를 사실상 멈췄다고 했고, 그중 1명은 Anthropic이 10월부터 이 작업을 보류해 왔다고 했다. OpenAI의 중단은 11월 30일 디인포메이션이 먼저 보도했다. NSA와 세 회사는 로이터의 질의에 바로 답하지 않았다.

이어 7일 [알자지라](https://www.aljazeera.com/economy/2026/12/7/openai-ceo-sam-altman-says-humanity-on-the-eve-of-the-singularity)가 전한 a16z 팟캐스트에서 샘 올트먼 OpenAI CEO는 최첨단 연구소의 암호 연구 규제에 정부가 관여해야 할 것이라고 했다. 8일 NSA는 Axios에 낸 입장에서 "not slowing down advances in technology, contrary to reports"(보도와 달리 기술 발전을 늦추고 있지 않다)라고 했다고 [UPI](https://www.upi.com/Top_News/US/2026/12/08/nsa-ai-foreign-intelligence-threats/8281796756428)가 전했다. 같은 기사로 한 미 당국자는 NSA가 회사들에 구속력 있는 제한을 걸 법적 권한이 없다고 보고 있다고 했다.

## 업계의 일정

**공식 발표가 약점의 내용을 밝히지 않은 사이, 몇몇 회사는 날짜를 내놨다.** 2일 아마존·Anthropic·애플·클라우드플레어·구글·마이크로소프트·OpenAI·오라클 8곳은 [OpenAI가 게시한 성명](https://openai.com/index/joint-statement-post-quantum-cryptography/)에서 NIST 양자내성 표준으로 가능한 한 빨리 옮기라는 정부 지침을 지지한다고 했고, 구체적인 일정은 적지 않았다. 지금 성명 페이지에는 메타가 더해져 9곳이 올라 있다.

- 3일(현지) [구글](https://blog.google/security/keeping-https-connections-safe-in-chrome/)은 2027년 3월 15일부터 크롬이 ECDSA P-256을 쓰는 인증기관(CA) 키를 믿지 않을 계획이라고 밝혔다. 사이트 운영자에게는 서버 키도 P-256에서 옮기고 하이브리드 ML-KEM 키 합의를 쓰라고 했으며, 글에 AI나 NSA 이야기는 없었다.
- 같은 3일 [클라우드플레어](https://blog.cloudflare.com/project-quantum-leap/)는 모든 제품과 내부 인프라의 양자내성 전환 목표를 2029년에서 2027년으로 앞당겼고, AI로 빨라진 연구가 더 서둘러야 할 이유를 줬다고 했다.
- OpenSSH 소스코드에는 3일 ssh-keygen이 만드는 기본 키를 ed25519에서 ECDSA P-384로 바꾸는 커밋이 올라왔다([GitHub 커밋](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8)). 커밋 메시지에 이유는 없다.

## 전문가 해석과 반론

**공식 문서가 곡선 이름을 밝히지 않자, 전문가들이 문구를 읽어 해석을 냈다.** 암호학자 필리포 발소르다는 2일 [글](https://words.filippo.io/nsa-advisory/)에서 NSA 점검 지침이 P-384·P-521만 남긴 것을 근거로, 256비트 타원곡선(P-256과 Curve25519 계열)이 깨졌거나 생각보다 크게 약할 가능성이 크다고 봤다. 그는 이것이 "reading between the lines"(행간을 읽은) 해석이라고 밝혔고, NSA가 RSA는 따로 짚지 않았다고 적었다.

보안 전문가 브루스 슈나이어는 3일 올린 NSA 권고 글에 덧붙인 메모에서 믿을 만한 소식통에게서 P-256이 깨졌다고 들었다고 적었다([슈나이어 블로그](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)). 그러면서 "I don't know the details (and they matter)"(세부 내용은 모르고, 그게 중요하다)라고 했고, 암호학자가 말하는 "깨졌다"는 기대보다 약하다는 뜻이지 운영 중인 시스템이 뚫린다는 뜻이 아니라고 본문에서 풀었다. 소식통은 밝히지 않았다.

5일 수학자 존 D. 쿡은 [블로그](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)에 소문이 구체적으로 바뀌고 있다며 한 추측을 소개했다. 새 알고리즘이 N비트 타원곡선 키의 보안을 N/2비트에서 N/3비트로 낮추고 RSA에는 변화가 없다는 것이다. 사실이라면 256비트 키는 128비트가 아니라 85비트 보안이 되고 384비트 키가 128비트가 된다. 보안 비트가 1 줄면 깨는 데 드는 계산이 절반이 되니, 128비트에서 85비트는 계산량이 약 2⁴³분의 1로 준다는 뜻이다. 다만 쿡은 그래도 일상적인 뜻으로 "깨졌다"는 말은 아니라며, 85비트를 깨는 데 드는 에너지 값을 자기 어림셈으로 1천만~10억 달러로 잡았다.

반대쪽 목소리도 있었다. NSA에서 34년 일한 롭 조이스는 링크드인에 사람들이 정부 권고를 지나치게 읽고 추측을 듣고 있다며 "There is no break of RSA. Elliptic curve crypt is still solid."(RSA는 깨지지 않았다. 타원곡선 암호는 여전히 튼튼하다)라고 썼다([Breaking Defense](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/)). 그는 이것이 전략적 경고이지 당장의 비상사태는 아니라고 했다.

비트코인 쪽에서는 블록스트림 CEO 애덤 백이 이번 권고에 새로운 것이 없다고 봤다. [코인데스크](https://www.coindesk.com/tech/2026/12/03/u-s-says-ai-discoveries-affect-cryptography-in-use-is-bitcoin-s-math-at-risk)에 따르면 그는 NSA가 2022년 지침에서 이미 일부 국가안보 연결에 더 큰 P-384를 요구했다는 점을 들었다. 반면 클라우드플레어의 매슈 프린스 CEO는 X에 "Yes, we were briefed on something. Yes, it's a big deal."(무언가를 브리핑받았고, 큰 일이다)이라고 썼다고 같은 기사가 전했다.

## 비트코인과 보안주

**3일(현지) 비트코인은 장중 14% 넘게 떨어져 5만 달러 초반까지 밀렸다.** [서울경제](https://m.sedaily.com/article/20122623)가 전한 이 값은 2024년 8월 이후 가장 낮았고, 기사는 AI의 빠른 발전이 기존 암호 체계를 무력화할 수 있다는 우려를 하락 까닭으로 들었다. 같은 기사로 비트코인 대량 보유 기업 스트래티지는 15.49%, 코인베이스는 9.92% 내렸다.

반대로 사이버보안주는 올랐다. [MTN](https://news.mtn.co.kr/article/2026120406350363738)이 전한 3일 마감에서 클라우드플레어와 크라우드스트라이크는 각각 13%가량, 팔로알토네트웍스는 14% 올랐고, 기사는 AI 발전에 따른 암호 체계 안전성 우려를 그 배경으로 들었다.

하락은 주말까지 이어졌다. [스트레이트뉴스](https://www.straightnews.co.kr/news/articleView.html?idxno=317008)가 전한 4일 비트코인은 2024년 8월 이후 처음 5만 달러 아래로 내려갔고, [CNBC](https://www.cnbc.com/2026/12/05/bitcoin-ai-encryption-quantum-risk.html)가 Coin Metrics 자료로 전한 5일 저점은 40,906.74달러였다. 이는 2024년 1월 이후 가장 낮고 11월 4일보다 약 50% 낮은 값이며, CNBC는 NSA가 암호 업그레이드를 경고한 뒤 이번 주 매도가 거세졌다고 적었다.

**해설:** 비트코인이 영향을 받는지는 공식 문서가 말하지 않는다. 비트코인 서명은 secp256k1이라는 256비트 곡선을 쓰는데, NSA와 두 회사 모두 약점이 있는 곡선의 이름을 밝히지 않았고, NYT 보도도 어떤 곡선인지는 적지 않았다. 시장은 곡선 이름이 나오기 전에 먼저 움직였다.

## 확인된 것과 공개되지 않은 것

**공식 문서로 확인된 것은 '발견이 있었다'와 '당장의 위협은 아니다' 두 가지다.**

- 미 정부: AI 회사들이 지금 쓰는 일부 암호에 영향을 주는 발견을 알려 왔다([NSA](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/), 2일). 현재 평가로는 최근 AI 발전이 즉각적이고 광범위한 위협은 아니다([NSA·CISA·국가사이버국장실](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), 2일). NIST는 자기 양자내성 표준의 안전성을 여전히 확신하고, 기존 알고리즘의 폐기 일정은 앞당긴다([NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), 3일).
- 두 회사: 약점은 수학 자체에 있고 NIST 양자내성 표준과 무관하며, 당장 대중에 대한 위협은 아니다. 정부에 알렸고 자사 전환을 2027년 상반기로 앞당긴다([공동성명](https://www.anthropic.com/news/joint-statement-cryptography), 5일).
- 업계 일정: 크롬은 2027년 3월 15일부터 P-256 인증기관 키를 믿지 않을 계획이고([구글](https://blog.google/security/keeping-https-connections-safe-in-chrome/), 3일), [OpenSSH](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8) 소스에는 3일 기본 키를 P-384로 바꾸는 커밋이 올라왔다.

**아직 공개되지 않은 것은 약점의 내용 자체다.**

- 어떤 암호인지: 공식 발표에는 없다. 타원곡선 암호라는 것은 [NYT](https://www.inquirer.com/news/nation-world/ai-national-security-break-encryption-elliptic-curve-cryptography-anthropic-openai-china-20261208.html)가 익명 소식통을 들어 7일 보도한 내용이고, 두 회사는 확인하지 않았다.
- 얼마나 약해졌는지: N비트 키의 보안이 N/3비트로 낮아진다는 것은 [쿡](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)이 소개한 추측이고, P-256이 깨졌다는 것은 [슈나이어](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html)가 이름을 밝히지 않은 소식통에게 들은 말이다. 반면 [조이스](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/)는 타원곡선 암호가 여전히 튼튼하다고 했다.
- 언제, 어떻게 찾았는지: 두 회사는 방법과 시점을 공개하지 않는다고 했다. 10월·11월이라는 시점은 NYT 소식통의 말이다.
- 연구 제한이 정식 규칙이 될지: [로이터](https://www.theblock.co/news/regulation/2026-12-06-nsa-weighs-restrictions-on-ai-powered-cryptography-research-as-google-openai-and-anthropic-pause-work-reuters-450823)는 알 수 없다고 했고, [NSA](https://www.upi.com/Top_News/US/2026/12/08/nsa-ai-foreign-intelligence-threats/8281796756428)는 8일 기술 발전을 늦추고 있지 않다고만 했다.

## 다음에 볼 것

- **NIST가 예고한 새 폐기 일정이 나오는지.**
  3일 [NIST](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security)는 양자 컴퓨터에 취약한 알고리즘의 폐기 일정을 더 공격적으로 고쳐 곧 내겠다고 했지만 날짜와 대상 알고리즘은 적지 않았다. [NIST](https://www.nist.gov/news-events/news/2026/10/nist-report-provides-guidelines-transition-post-quantum-cryptography)가 10월 27일 정리한 연방 전환 기한은 중요 시스템의 키 합의 2030년, 전자서명 2031년, 연방 시스템 전체 2035년이다.
  NIST 양자내성암호 페이지와 발표문에 새 일정이 실리는지, 타원곡선과 RSA를 따로 다루는지 본다.
  10월 [NIST 지침](https://nvlpubs.nist.gov/nistpubs/ir/2026/NIST.IR.8547.pdf)은 타원곡선(ECDSA)과 RSA 서명에 같은 기한(2030년 이후 비권장, 2035년 이후 금지)을 두었다. 새 일정에서 타원곡선을 RSA보다 이르게 잡으면 두 방식의 기한이 처음 갈리고, 같은 일정으로 두면 어느 쪽이 약해졌는지는 계속 문서에 나오지 않는다.
- **약점이 있는 곡선의 이름이 공식 문서에 나오는지.**
  5일 공동성명은 어떤 암호인지 밝히지 않았고([공동성명](https://www.anthropic.com/news/joint-statement-cryptography)), 7일 타원곡선이라는 보도는 익명 소식통에 기댄 것이다([필라델피아 인콰이어러](https://www.inquirer.com/news/nation-world/ai-national-security-break-encryption-elliptic-curve-cryptography-anthropic-openai-china-20261208.html)).
  NSA·NIST·CISA 발표나 두 회사의 후속 글에 곡선 이름이 실리는지, 구글이 크롬의 2027년 3월 15일 일정을 바꾸는지 본다.
  곡선 이름이 나오면 그 곡선을 쓰는 곳을 문서로 따질 수 있고(비트코인은 secp256k1이 지목될 때 해당한다), 나오지 않으면 지금의 해석과 추측이 그대로 남는다.
- **NSA의 연구 제한 방안이 정식 요건이 되는지.**
  6일 로이터는 보안 인가와 우선 열람 같은 방안이 정식 요건이 될지는 알 수 없다고 했고([The Block](https://www.theblock.co/news/regulation/2026-12-06-nsa-weighs-restrictions-on-ai-powered-cryptography-research-as-google-openai-and-anthropic-pause-work-reuters-450823)), 8일 NSA는 기술 발전을 늦추고 있지 않다고 했다([UPI](https://www.upi.com/Top_News/US/2026/12/08/nsa-ai-foreign-intelligence-threats/8281796756428)).
  행정명령이나 NSA·상무부 발표, AI 회사의 이용 정책에 암호 연구 제한이 실리는지 본다.
  문서로 나오면 AI 회사의 암호 연구가 정부 감독 아래로 들어가는 것이고, 나오지 않으면 제안이 정식 요건이 됐는지 확인하기 어렵다.

## 출처

- 정부·표준 기구: [NSA 권고(Breaking Defense 보도)](https://breakingdefense.com/2026/12/nsa-urges-immediate-shift-to-post-quantum-encryption-for-national-security-systems/), [NSA·CISA·국가사이버국장실 공동 성명](https://www.cisa.gov/news-events/news/joint-statement-recent-advances-cryptographic-and-cybersecurity-capabilities), [NIST 성명](https://www.nist.gov/pqc/nist-statement-implications-recent-research-cryptographic-security), [NIST 전환 지침 발표](https://www.nist.gov/news-events/news/2026/10/nist-report-provides-guidelines-transition-post-quantum-cryptography), [CIRG 성명](https://cirg.org/statements/1/)
- 회사 발표: [Anthropic·OpenAI 공동성명](https://www.anthropic.com/news/joint-statement-cryptography), [양자내성 전환 공동성명](https://openai.com/index/joint-statement-post-quantum-cryptography/), [구글 크롬](https://blog.google/security/keeping-https-connections-safe-in-chrome/), [클라우드플레어](https://blog.cloudflare.com/project-quantum-leap/), [OpenSSH 커밋](https://github.com/openssh/openssh-portable/commit/5b63da24d393ec5f08ec4371e09b692fc86587a8)
- 전문가 글: [필리포 발소르다](https://words.filippo.io/nsa-advisory/), [브루스 슈나이어](https://www.schneier.com/blog/archives/2026/12/nsa-urging-transition-to-post-quantum-cryptography.html), [존 D. 쿡](https://www.johndcook.com/blog/2026/12/05/dlp-attack/)
- 보도: [벤처비트](https://venturebeat.com/security/nsa-cites-ai-discoveries-in-encryption-warning-as-a-cryptographer-says-the-threat-may-not-require-quantum-computers), [알자지라 올트먼](https://www.aljazeera.com/economy/2026/12/7/openai-ceo-sam-altman-says-humanity-on-the-eve-of-the-singularity), [The Block 로이터 전재](https://www.theblock.co/news/regulation/2026-12-06-nsa-weighs-restrictions-on-ai-powered-cryptography-research-as-google-openai-and-anthropic-pause-work-reuters-450823), [The Block NYT 보도](https://theblock.co/news/web3/2026-12-08-anthropic-openai-weakness-elliptic-curve-cryptography-nyt-451185), [필라델피아 인콰이어러 NYT 전재](https://www.inquirer.com/news/nation-world/ai-national-security-break-encryption-elliptic-curve-cryptography-anthropic-openai-china-20261208.html), [UPI](https://www.upi.com/Top_News/US/2026/12/08/nsa-ai-foreign-intelligence-threats/8281796756428), [코인데스크](https://www.coindesk.com/tech/2026/12/03/u-s-says-ai-discoveries-affect-cryptography-in-use-is-bitcoin-s-math-at-risk)
- 시장: [서울경제](https://m.sedaily.com/article/20122623), [MTN](https://news.mtn.co.kr/article/2026120406350363738), [스트레이트뉴스](https://www.straightnews.co.kr/news/articleView.html?idxno=317008), [CNBC](https://www.cnbc.com/2026/12/05/bitcoin-ai-encryption-quantum-risk.html)
