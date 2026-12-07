# Ch02 핵심 OX 퀴즈

기존 OX 문제에서 이 단원의 주요 원리, 기술 간 비교, 결과 해석을 확인하는 11문항을 골랐습니다.

해설의 객관식 번호와 페이지·시간 표기는 원본 퀴즈의 근거입니다.

## 문제

**1.** PDx는 biomarker profile로 환자 하위군을 나누고, PRx는 그 하위군에 맞는 약을 준다. ( O / X )

**2.** Bulk 분석에서 소수 cancer stem cell의 변화가 잘 안 보이는 주된 이유는, 조직을 섞는 과정에서 DNA·RNA가 손상되기 때문이다. ( O / X )

**3.** 9/15 정리 슬라이드는 Smart Laser Gun을 TEA-graph, SLACS, Tissue transfer의 세 요소로 정리했다. ( O / X )

**4.** Same cell multiomics는 SLACS의 Feature 3이다. ( O / X )

**5.** SLACS는 IR을 세포에 직접 쏘아 세포 주변을 태워 자르기 때문에 분자 손상이 적다. ( O / X )

**6.** 세포 유형별 개수는 같고 배치만 다른 두 종양 조직의 차이는, 요소 간 관계를 edge로 남기는 TEA-graph로 잡을 수 있다. ( O / X )

**7.** Risk heatmap이 강한 위치를 보면, 그 위치에서 예후를 일으킨 원인 gene까지 확정할 수 있다. ( O / X )

**8.** COSMIC은 세포 구성, 세포 간 상호작용, 세포의 공간 구조라는 공간 문법(spatial grammar)을 미리 학습해, 기존 방식의 약 1/10 크기 코호트로도 예후 영역을 찾는 것을 목표로 한다. ( O / X )

**9.** TNBC 사례에서는 항암치료 후 살아남은 cancer stem cell 약 40개를 SLACS로 분리해 Disease MoA의 단서를 찾았고, 이 과정에서 GPX4 variant를 찾았다. ( O / X )

**10.** Smart Laser Gun의 두 CDx 사례(AGAF, ECM)는 모두 새 병용 약을 설계하는 것이 아니라 기존 약을 누구에게 쓸지 가려내는 것이 목적이었다. ( O / X )

**11.** 9/15 정리에서 osteoporosis의 Scl-Ab 사례는 'Drug MoA discovery → combination target' 유형이다. ( O / X )

## 정답표

| 번호 | 정답 | 번호 | 정답 | 번호 | 정답 |
|---:|:---:|---:|:---:|---:|:---:|
| 1 | O | 5 | X | 9 | O |
| 2 | X | 6 | O | 10 | O |
| 3 | O | 7 | X | 11 | O |
| 4 | X | 8 | O |  |  |

## 해설

**1. O** PDx(Personalized Diagnostics)는 환자 profiling으로 하위군을 나누고, PRx(Personalized Therapeutics)는 하위군에 맞는 약을 준다. 모두에게 같은 약을 주고 반응을 평균하는 방식은 강의가 대비한 "One Treatment Fits All"이다. [p.8, 14 / 09/09] (객관식 1번)

**2. X** 원인은 손상이 아니라 wash out이다. 소수 세포의 신호가 주변 다수 세포와 섞여 평균에서 씻겨 나간다. 오히려 DNA·RNA 손상은 LCM의 UV가 일으키는 문제다. [p.18–20, 24 + 강의 설명 / 09/09] (객관식 3번)

**3. O** 9/15 정리 슬라이드의 세 요소다. TEA-graph는 공간 맥락으로 영역을 찾고, SLACS는 분자 손상을 최소화하며 세포를 분리하고, Tissue transfer는 same cell multiomics를 가능하게 한다. ⚠ 강의는 Tissue transfer를 하이드로젤 접착제로 조직을 옮기는 연구라고만 소개했고, same cell multiomics가 어떻게 가능해지는지는 설명하지 않았다. [캡처 19 / 09/15] (객관식 4번)

**4. X** Feature 3은 공간 정보 보존이다. Same cell multiomics는 Tissue transfer의 역할이다. [p.22 / 09/09, 캡처 19 / 09/15] (객관식 6번)

**5. X** IR을 세포에 직접 쏘면 세포가 열로 증발한다. 그래서 IR을 흡수하는 metal oxide 층을 넣고, 그 층이 만든 물리적 힘으로 세포를 밀어낸다. 주변을 태워 자르는 것은 LCM 방식이다. [p.22 + 강의 설명 / 09/09] (객관식 7번)

**6. O** 구성은 같고 배치가 다르므로 관계를 edge로 남기는 graph 표현이 필요하다. 세포 유형별 빈도 분석이나 bulk 분석은 배치 정보를 잃고, patch 기반 모델은 세포 수준 특징만 준다. [p.31–33, 37 / 09/09] (객관식 9번)

**7. X** Heatmap은 예후 예측과 관련된 위치를 알려 줄 뿐이다. 그 위치의 분자 특징은 SLACS로 분리해 측정해야 알 수 있고, 원인 관계는 별도로 검증해야 한다. [p.33, 36, 38 / 09/09] (객관식 10번)

**8. O** ⚠ 강의는 COSMIC의 효율(약 1/10 크기 코호트)을 아직 '가정'으로 소개했다. 출발점은 GBM에서 Ki-67이라는 분자 정보 하나를 더했을 때 안 보이던 마커가 보인 경험이었다(강의 설명). [캡처 14–15, 17 / 09/15, 강의 설명 / 09/09·09/15] (객관식 11번)

**9. O** TNBC는 항암치료 후 살아남은 희귀 세포에서 병의 기전(Disease MoA)을 찾은 사례다. 강의 설명에 따르면 GPX4 variant는 전사된 뒤 RNA 단계에서 생긴 변화이고, 대규모 환자 데이터에서 이 변이가 있으면 생존이 나빴다. ⚠ p.27 생존곡선에는 어느 쪽이 변이군인지 범례가 보이지 않는다. [p.26–27 + 강의 설명 / 09/09] (객관식 12·13번)

**10. O** CDx는 약이 잘 들을 환자를 가려내는 진단이다. AGAF 사례는 VEGFR TKI + ICI, ECM 사례는 면역관문억제제를 누구에게 쓸지 고르는 데 목적이 있었다. 새 병용 약 설계는 osteoporosis 사례다. ⚠ AGAF와 병용 요법의 반응 방향은 전사 일부가 엇갈리므로, 강의 후반부 문장("AGAF가 있으면 잘 듣는다")을 기준으로 한다. ⚠ ECM 사례의 암종은 슬라이드에 적혀 있지 않다. [p.26, 37 + 강의 설명 / 09/09, 캡처 9, 14, 16 / 09/15] (객관식 16번)

**11. O** 9/15 정리의 네 유형: ① Disease MoA → target marker(TNBC, GPX4 variant) ② Drug MoA → combination target(Scl-Ab, osteoporosis) ③ AI 기반 예후 marker → CDx marker(AGAF, VEGFR TKI + ICI) ④ AI 기반 예후 marker → target marker(GBM, TAOK1). 이 목록은 Ch2 PDF p.26의 네 패널(오가노이드 패널 포함)과 구성이 다르다. [캡처 9 / 09/15] (객관식 18번)
