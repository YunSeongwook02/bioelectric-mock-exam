# 디지털 pathology와 AI 시험 대비 퀴즈

10/22 강의자료 p.1–54 기반 · 61문항(기본 40 + 복합형 10 + 다른 각도 반복 11) · 5지선다 · 전 구간 전사본 없음

강의 슬라이드의 개념·과정·그림을 기준으로 만든 연습문제이며 공식 기출·출제 예고가 아니다. 전사본이 없어 실제 설명·강조·생략 여부는 확인하지 못했다. 질문에 필요한 조건은 각 문항 안에 넣었다. **적절하지 않은 설명**을 고르는 문항에서는 잘못된 설명 하나를 고른다.

수업 중 퀴즈 정리본 10문항의 표현을 참고해 과정·대상·인과관계의 바꿔치기를 반영했다. 해당 정리본의 AI 판단 정답은 공식 정답으로 이용하지 않았다. 디지털 pathology 수업 자체의 퀴즈 기록은 그 정리본에 없다. 부정형·긍정형·적용형을 섞어 개념을 연습하도록 구성했다.

문항은 세 묶음이다. **1–40번**은 한 문항에서 개념 하나를 묻는다. **41–50번**은 수업 중 퀴즈와 같은 형식으로, 선지마다 다른 기술·개념을 하나씩 넣고 그중 틀린 설명 하나를 고른다. **51–61번**은 1–40번에서 다룬 핵심 개념을 정의가 아닌 적용·해석·오개념 교정의 각도로 다시 묻는다. 같은 개념을 여러 방식으로 맞혀야 이해했다고 볼 수 있도록, 핵심 개념의 반복은 의도한 것이다.

| 범위 | 문항 | 출제 의도 |
|---|---|---|
| 조직·표본·imaging | 1–6, 8 | 형태·배치의 의미, 표본 준비, H&E, 스캔 기능, 정량화 이후 과제 |
| supervised learning·patch 처리 | 7, 9–16 | patch 단위 annotation의 한계, 입력·구조·label, WSI 규모와 patch 분할, patch 흐름, 하나의 image와 여러 임상 label |
| MIL·조직 context | 17–24 | bag supervision, aggregation, neighbor·장거리 관계, 구조 개선 |
| pretraining·자기지도·foundation model | 25–32 | representation transfer, 동결 조건, 목표 생성, few-shot 해석 |
| 공간 omics·다중 모달 | 33–38 | 위치·분자 정보, 예측과 측정, PCC, 모달 통합 |
| 신약 개발·연구 적용 | 39–40 | target 탐색과 임상 근거의 구분, AI 선택·조직 분리 연결 |
| 복합형(수업 중 퀴즈 형식) | 41–50 | 단원 안의 여러 기술을 한 문항에서 비교: 표본·staining·스캔, WSI 모델 4종, 학습 방식, aggregation, 자기지도·foundation model, 공간 omics, 자료의 종류, 신약 개발, CNN·context, supervised learning 데이터 |
| 다른 각도 반복 | 51–61 | embedding 방향, 슬라이드 label과 개별 patch, aggregator 교체, frozen transfer, 자기지도 목표, 예측과 측정, PCC, 국소·전역 context, H&E 판독, FFPE 분자 분석, MIL 비유 |

위 문항 수는 복습을 위한 배분이며 실제 시험의 단원별 비중을 예측한 값이 아니다. 숫자·회사·연도 암기는 출제하지 않았다. 보조적인 스캔 기능은 디지털 image가 만들어지는 원리이므로 포함했고, 마지막 연구 사례는 제품명이 아닌 AI 예측과 생물학적 검증의 연결만 물었다.

## 문제

### 1. pathology image에서 tumor와 immune cell의 공간 관계를 분석할 때 기대할 수 있는 정보는?

a. 개별 세포의 gene expression level에 관한 직접 측정값

b. tumor 주변의 immune cell 배치에 관한 형태학적 단서

c. 조직 제작 전 nucleic acid 손상 정도에 관한 직접 측정값

d. 환자의 치료 후 survival 기간에 관한 관찰 기록

e. 환자의 germline mutation 여부에 관한 직접 측정값

### 2. FFPE 조직을 준비할 때 fixation 이후의 처리 순서로 옳은 것은?

a. clearing → dehydration → embedding → staining → section 제작

b. dehydration → clearing → embedding → section 제작 → staining

c. dehydration → embedding → clearing → section 제작 → staining

d. dehydration → clearing → section 제작 → embedding → staining

e. dehydration → section 제작 → clearing → embedding → staining

### 3. formalin fixation과 paraffin embedding의 역할에 대한 설명 중 적절하지 않은 것은?

a. paraffin embedding은 얇은 section을 자르는 과정에서 조직을 기계적으로 지지한다.

b. formalin fixation은 조직의 protein을 cross-linking시켜 구조를 안정화한다.

c. formalin fixation은 protein cross-linking을 줄여 nucleic acid 분석을 쉽게 하는 처리다.

d. fixation과 embedding은 각각 구조 안정화와 section 지지라는 서로 다른 역할을 맡는다.

e. formalin fixation을 했더라도 얇은 section을 만들기 위해 조직에 별도의 기계적 지지를 제공할 수 있다.

### 4. 조직을 빠르게 준비하면서 nucleic acid의 온전함을 상대적으로 잘 보존하려고 한다. Frozen과 FFPE를 비교한 판단으로 가장 적절한 것은?

a. FFPE를 고려하되 paraffin embedding이 cross-linking을 해소하는 점을 활용한다.

b. Frozen을 고려하되 동결과 section 제작으로 생기는 형태 변형을 살핀다.

c. Frozen을 고려하되 세포 세부 구조가 FFPE보다 잘 보존된다고 본다.

d. FFPE를 고려하되 formalin fixation이 nucleic acid fragmentation을 줄이는 점을 활용한다.

e. FFPE를 선택한다. formalin 처리에서 생긴 cross-link는 RNA 분석에 영향을 주지 않는다.

### 5. H&E staining에서 성분과 주로 강조되는 구조·색의 연결로 옳은 것은?

a. Hematoxylin — 핵·청보라색 / Eosin — cytoplasm과 extracellular matrix·분홍색

b. Hematoxylin — 핵·분홍색 / Eosin — cytoplasm과 extracellular matrix·청보라색

c. Hematoxylin — extracellular matrix·분홍색 / Eosin — 핵과 cytoplasm·청보라색

d. Hematoxylin — cytoplasm·청보라색 / Eosin — 핵과 extracellular matrix·분홍색

e. Hematoxylin — 핵·청보라색 / Eosin — cytoplasm과 extracellular matrix·노란색

### 6. 전 슬라이드 스캐너에서 AutoFocus, line scanning, TDI의 기능을 올바르게 연결한 것은?

a. AutoFocus: 영역별 초점 조절 / line scanning: 신호 누적 / TDI: 이동 중 선 image 획득

b. AutoFocus: 신호 누적 / line scanning: 이동 중 선 image 획득 / TDI: 영역별 초점 조절

c. AutoFocus: 영역별 초점 조절 / line scanning: 이동 중 선 image 획득 / TDI: 이동에 동기화한 신호 누적

d. AutoFocus: 선 image 획득 / line scanning: 영역별 초점 조절 / TDI: 이동에 동기화한 신호 누적

e. AutoFocus: 해상도에 따라 line을 합침 / line scanning: 밝기 보정 / TDI: 조직 깊이에 따라 초점 재설정

### 7. patch마다 전문가가 암·정상 label을 붙여 학습하는 patch-level supervised learning 모델의 어려움으로 옳은 것은?

a. patch별 예측을 얻으면 이를 슬라이드 수준 예측으로 모을 방법이 없다.

b. patch label은 환자의 survival 기록에서 자동으로 얻어 annotation 부담이 거의 없다.

c. 크게 뭉친 암은 영역이 넓어 흩어진 작은 암보다 경계 표시가 더 어렵다.

d. patch 수가 많고 흩어진 작은 암은 표시하기 어려워 전문가 annotation 부담이 크다.

e. WSI의 진단 label을 각 patch에 복제해도 흩어진 작은 병변의 정확한 위치 label을 얻을 수 있다.

### 8. pathology 슬라이드를 디지털화한 뒤 computational pathology로 조직 패턴을 정량화했다. 강의자료가 제시한 그다음 과제로 가장 적절한 것은?

a. 정량화한 패턴 가운데 어떤 것이 임상적으로 유의미한 정보를 주는지 학습한다.

b. 스캔 resolution을 높여 정량화한 패턴의 개수를 최대한 늘리는 데 집중한다.

c. 정량화한 패턴을 pathologist의 판독 없이 그대로 진단 결과로 확정한다.

d. 디지털 슬라이드의 원격 판독과 공유가 가능한지를 다시 확인한다.

e. 정량화 전에 사용한 scanner 종류만 분류하고, 조직 패턴과 임상 결과의 관계는 사용하지 않는다.

### 9. H&E image에서 tumor grade를 예측하는 supervised learning 모델의 세 요소를 옳게 연결한 것은?

a. 입력 — H&E image / 구조 — tumor grade / 출력 label — neural network의 연결 방식

b. 입력 — H&E image / 구조 — 정보를 처리하는 neural network / 출력 label — tumor grade

c. 입력 — tumor grade / 구조 — 정보를 처리하는 neural network / 출력 label — H&E image

d. 입력 — neural network의 연결 방식 / 구조 — H&E image / 출력 label — tumor grade

e. 입력 — tumor grade / 구조 — H&E staining protocol / 출력 label — patch의 원본 pixel

### 10. CNN의 설계 직관인 spatial invariance와 local dependence에 대한 설명으로 옳은 것은?

a. 물체가 이동하면 다른 종류로 구분하고, 가까운 영역끼리 독립 처리하려는 생각이다.

b. 물체가 이동해도 feature를 알아보고, 가까운 영역보다 먼 영역의 관계를 우선하는 생각이다.

c. 물체가 이동해도 feature를 알아보고, 가까운 영역의 관계를 활용하려는 생각이다.

d. 물체가 이동하면 다른 종류로 구분하고, 국소 image 대신 환자 label을 입력하는 생각이다.

e. feature의 위치가 조금만 바뀌어도 다른 것으로 취급하며, 가까운 영역 사이의 관계는 고려하지 않는다.

### 11. 슬라이드 수준의 survival 결과만 있는 pathology WSI를 patch로 나누었다. patch별 학습 label에 대해 적절한 해석은?

a. survival 결과가 슬라이드에 연결되므로 각 patch의 prognosis 기여도가 같은 값으로 알려진다.

b. survival 결과가 슬라이드에 연결되므로 각 patch의 주변 조직 관계가 정답으로 주어진다.

c. survival 결과가 슬라이드에 연결되므로 각 patch의 기여는 학습으로 추정해야 한다.

d. survival 결과가 슬라이드에 연결되므로 각 patch의 암 여부가 개별적으로 알려진다.

e. survival 결과가 슬라이드에 연결되므로 각 patch의 사망 원인이 각각 확인된다.

### 12. WSI에서 슬라이드 수준의 임상 결과를 예측하는 처리 순서로 옳은 것은?

a. patch 분할 → 슬라이드 representation aggregation → patch feature extraction → 결과 예측

b. 슬라이드 representation aggregation → patch 분할 → patch feature extraction → 결과 예측

c. patch feature extraction → patch 분할 → 결과 예측 → 슬라이드 representation aggregation

d. patch 분할 → patch feature extraction → 슬라이드 representation aggregation → 결과 예측

e. 슬라이드 결과 예측 → WSI 분할 → 예측에 따른 patch feature extraction → aggregation

### 13. whole-slide image(WSI)를 모델에 넣기 전에 224×224 같은 patch로 나누는 이유로 가장 적절한 것은?

a. patch로 나누면 각 patch에 환자의 임상 label이 개별적으로 부여되기 때문이다.

b. WSI 한 장이 수십억 pixel에 이를 만큼 커서 작은 단위로 처리해야 하기 때문이다.

c. patch로 나누면 staining 조건에 따른 image의 색 차이가 제거되기 때문이다.

d. patch로 나누면 멀리 떨어진 조직 사이의 관계가 자동으로 보존되기 때문이다.

e. patch로 나누면 공간 좌표를 따로 기록하지 않아도 tissue 안의 인접성이 자동으로 보존된다.

### 14. patch feature extractor와 aggregator의 역할에 대한 설명 중 적절하지 않은 것은?

a. Aggregator는 여러 patch representation을 모아 슬라이드 수준의 representation을 만들 수 있다.

b. feature extractor는 개별 patch의 image 정보를 학습된 수치 representation으로 바꿀 수 있다.

c. 임상 결과 예측기는 통합된 슬라이드 representation을 목표 출력으로 연결할 수 있다.

d. Aggregator는 각 patch의 pixel에서 feature를 extraction해 patch별 vector를 만드는 부분이다.

e. 평균과 attention은 모두 여러 patch representation을 하나의 slide representation으로 모으는 데 쓰일 수 있다.

### 15. 두 병원에서 얻은 H&E image의 색감이 달랐고 모델의 예측 점수도 달랐다. 이 정보만으로 판단할 때 적절한 해석은?

a. 임상 label로 학습한 모델의 점수이므로 image의 색 차이를 임상 결과 차이로 해석한다.

b. staining 조건이 image 외관을 바꿀 수 있어 점수 차이를 생물학적 차이와 구분해 조사한다.

c. image를 embedding으로 바꿨으므로 색 차이가 수치 representation에 주는 영향은 제거된 것으로 본다.

d. 두 병원 모두 H&E를 사용했으므로 staining 조건이 image에 준 영향은 제거된 것으로 본다.

e. 색감이 달라졌다는 사실은 두 병원의 tumor grade 분포가 반드시 다르다는 증거다.

### 16. 같은 pathology 보관소의 WSI로 (가) tumor 종류, (나) tumor grade, (다) survival 일수를 각각 예측하는 모델을 만든다. 세 과제의 관계로 옳은 것은?

a. 출력 label이 다르므로 각 과제의 입력은 서로 다른 staining의 image이어야 한다.

b. 입력 image가 같으므로 세 과제는 같은 출력 label을 학습하는 하나의 과제다.

c. 같은 image 입력을 서로 다른 임상 출력 label과 연결해 다른 예측 과제가 된다.

d. survival 일수는 WSI에서 직접 측정되므로 임상 기록과 연결할 필요가 없다.

e. WSI가 같으므로 세 과제의 정답 label도 서로 변환할 수 있고 하나의 confusion matrix로 평가한다.

### 17. patch별 label 없이 슬라이드 진단 label을 사용하는 MIL의 bag·instance·supervision 신호를 옳게 연결한 것은?

a. Bag — 슬라이드 / Instance — patch / supervision 신호 — 슬라이드 진단

b. Bag — 슬라이드 / Instance — patch / supervision 신호 — patch별 조직 정답

c. Bag — patch / Instance — 슬라이드 / supervision 신호 — patch별 조직 정답

d. Bag — patch / Instance — 슬라이드 / supervision 신호 — 슬라이드 진단

e. Bag — 환자의 survival label / Instance — 한 장의 WSI / supervision 신호 — patch에서 뽑은 feature

### 18. 슬라이드 진단 label만으로 학습하는 MIL에 대한 설명 중 적절하지 않은 것은?

a. 개별 patch의 representation을 aggregation해 슬라이드 수준의 예측에 활용할 수 있다.

b. 같은 슬라이드의 patch들이 임상 결과와 서로 다르게 관련될 수 있다.

c. 슬라이드 진단 label을 사용하므로 각 patch의 진단 정답도 학습 전에 알려져 있다.

d. patch별 전문가 annotation이 부족한 상황에서도 bag 수준의 supervision을 활용할 수 있다.

e. bag 내부에서 어떤 instance가 슬라이드 예측에 더 큰 영향을 미치는지는 별도의 모델 해석을 통해 살필 수 있다.

### 19. patch별 label이 없는 attention 기반 MIL에서 weight를 적용하는 대상과 목적은?

a. patch 원본의 좌표에 weight를 주어 임상 결과를 측정한다.

b. patch representation에 weight를 주어 슬라이드 representation을 구성한다.

c. 환자 survival 기간에 weight를 주어 patch image를 복원한다.

d. 슬라이드 label에 weight를 주어 patch별 정답을 구성한다.

e. patch별 실제 진단 label에 weight를 주고, 가장 큰 값의 label을 전체 환자 정답으로 지정한다.

### 20. 서로 비슷한 immune cell patch가 서로 다른 조직 환경에서는 다른 prognosis와 관련된다. 이를 반영하는 prognosis 모델의 설계로 가장 적절한 것은?

a. 개별 patch의 국소 소견을 환자의 prognosis label과 일대일로 연결한다.

b. patch feature와 주변 patch의 공간 관계를 함께 반영한다.

c. 각 patch의 feature를 extraction하되 patch 사이의 배치는 aggregation에서 제외한다.

d. 모든 patch에 동일한 prognosis 정보를 부여하고 지역 차이를 제거한다.

e. patch의 immune cell 수만 집계하고 인접 조직 유형이나 공간 위치는 feature에서 제외한다.

### 21. pathology WSI의 patch를 node로 나타낸 graph neural network(GNN)이 주변 조직 context를 반영하는 방식은?

a. 연결된 neighbor node의 feature를 aggregation해 대상 node의 representation을 갱신한다.

b. neighbor node의 임상 결과 label을 대상 node의 조직 image로 변환한다.

c. 각 node의 feature를 독립적으로만 계산하고 neighbor node의 정보는 제외한다.

d. 연결된 edge를 슬라이드 label로 바꾸어 대상 node의 representation을 갱신한다.

e. 이웃 node의 정보는 버리고 전체 WSI 평균을 계산해 모든 patch에 동일한 representation을 할당한다.

### 22. 슬라이드 수준 pathology 분석에서 넓은 조직 영역의 관계를 학습하려는 Transformer 구조에 대한 설명으로 옳은 것은?

a. 모든 patch에 같은 고정 weight를 주어 관계 분석을 평균으로 대체한다.

b. 개별 patch의 임상 정답을 생성해 슬라이드 수준 label을 대체한다.

c. 여러 patch representation 사이의 관계를 통합해 슬라이드 representation을 만든다.

d. patch 간 위치 관계를 원본 image의 staining 성분으로 바꾸어 입력한다.

e. patch의 입력 순서대로 독립적으로 분류하고 가장 먼저 처리한 patch를 slide representation으로 사용한다.

### 23. pathology WSI를 이용한 slide-level MIL, local-context GNN, global-context Transformer에 대한 설명 중 적절하지 않은 것은?

a. MIL에 GNN을 결합하면 patch별 정답 label로 인접 조직 context를 학습할 수 있다.

b. GNN은 연결된 patch의 feature를 aggregation해 인접한 조직 context를 반영할 수 있다.

c. MIL은 patch들의 bag에 주어진 슬라이드 label을 이용해 예측을 학습할 수 있다.

d. Transformer는 여러 patch representation의 관계를 통합해 슬라이드 수준 예측에 활용할 수 있다.

e. GNN의 연결을 공간적으로 가까운 patch 관계로 정하면 인접한 조직 정보를 사용할 수 있다.

### 24. patch representation에 임상적으로 중요한 조직 feature가 잘 담기지 않는다고 판단했다. aggregator를 개선하는 일과 구별되는 개선 방향은?

a. 같은 patch representation을 모으는 평균 aggregation을 학습형 aggregation으로 교체한다.

b. 같은 patch representation에 적용하는 attention aggregation weight의 계산을 바꾼다.

c. 같은 patch representation을 연결하는 그래프의 neighbor aggregation 방식을 바꾼다.

d. patch의 유용한 representation을 배우도록 feature extractor의 학습을 개선한다.

e. 동일한 patch embedding을 유지하고 patch 점수를 평균에서 최대값으로 바꾸어 표현의 내용을 다시 학습한다.

### 25. pathology image는 많고 임상 label이 적다. 자기지도 pretraining을 후속 임상 과제에 활용하는 순서로 적절한 것은?

a. 임상 label을 patch별 정답으로 복사한 후 무라벨 image로 임상 결과를 검증한다.

b. 임상 label로 feature를 pretraining한 후 같은 label을 무라벨 image에서 새로 측정한다.

c. 무라벨 image로 환자 survival 기간을 측정한 후 image 자체로 진단 결과를 검증한다.

d. image 자체로 만든 목표로 feature를 학습한 후 임상 label로 후속 예측을 학습한다.

e. 병리 진단 label로만 먼저 학습하고 같은 slide에서 label을 지워 test 성능을 평가한다.

### 26. pretraining한 feature extractor를 동결하고 새 분류 head를 학습한다. 이 설정에 대한 설명 중 적절하지 않은 것은?

a. 새 분류 head는 학습된 representation을 목표 범주의 출력으로 연결한다.

b. feature extractor의 기존 weight는 새 분류 학습 동안 고정된 상태다.

c. pretraining에서 얻은 feature representation을 후속 분류에 재사용하는 설정이다.

d. feature extractor와 새 분류 head의 weight를 함께 갱신하는 설정이다.

e. 동결 설정은 새 head의 학습과 pretraining 모델의 feature 사용을 동시에 허용한다.

### 27. 조직 image의 self-supervised learning과 supervised learning의 학습 목표를 비교한 설명으로 옳은 것은?

a. self-supervised learning은 image에서 만든 예측 목표를 사용하고, supervised learning은 제공된 진단 label을 사용할 수 있다.

b. self-supervised learning은 슬라이드별 임상 label을, supervised learning은 patch별 조직 label을 사용한다.

c. self-supervised learning은 제공된 진단 label을 사용하고, supervised learning은 image에서 만든 복원 목표를 사용한다.

d. self-supervised learning은 patch별 조직 label을, supervised learning은 슬라이드별 임상 label을 사용한다.

e. self-supervised learning은 image를 가리지 않고 전문가의 진단 label로 학습한다.

### 28. self-supervised learning에서 (가) 조직 image의 가린 부분을 예측하고, (나) 같은 조직 image의 서로 다른 view representation을 유사하게 학습한다. 두 목표를 구분한 설명으로 옳은 것은?

a. (가)는 sample 내부 정보 예측, (나)는 전문가가 준 patch별 조직 정답의 학습이다.

b. (가)는 서로 다른 view의 representation 관계 학습, (나)는 sample 내부 정보 예측이다.

c. (가)는 슬라이드 임상 결과 예측, (나)는 서로 다른 view의 representation 관계 학습이다.

d. (가)는 sample 내부 정보 예측, (나)는 서로 다른 view의 representation 관계 학습이다.

e. (가)는 진단 label을 예측하고, (나)는 두 view에서 나타난 진단 확률의 평균만을 구한다.

### 29. pathology image self-supervised learning의 teacher–student alignment에 대한 설명 중 적절하지 않은 것은?

a. 같은 원본에서 만든 서로 다른 crop을 활용하는 학습 구조와 연결할 수 있다.

b. Teacher와 student라는 두 모델 경로가 만든 representation을 정렬하는 목표를 둘 수 있다.

c. 가린 정보를 복원하는 목표와 representation을 정렬하는 목표는 구분해 이해할 수 있다.

d. Teacher는 각 patch의 진단 정답을 사람이 직접 입력하는 annotation 담당자를 뜻한다.

e. Teacher가 생성한 representation을 목표로 사용할 때 사람의 진단 label이 그 목표를 직접 제공하는 것은 아니다.

### 30. pathology foundation model을 pretraining한 후 여러 후속 과제에 적용하는 목적은?

a. 대규모 image에서 배운 공통 representation을 적은 label을 가진 과제에도 활용하기 위해서다.

b. 한 진단 과제의 출력 label을 다른 진단 과제의 임상 정답으로 사용하기 위해서다.

c. 특정 과제의 예측 점수를 다른 과제의 실제 측정값으로 변환하기 위해서다.

d. pretraining 데이터에서 얻은 임상 결과를 새 환자의 측정 결과로 사용하기 위해서다.

e. 한 과제의 label로 모델을 처음부터 학습한 뒤, 다른 과제에도 같은 output head를 그대로 사용하기 위해서다.

### 31. 동일한 분류 과제에서 클래스당 학습 label이 적을 때, foundation model의 representation을 쓴 방법이 비교 방법보다 높은 성능을 보였다. 이 결과의 해석으로 옳은 것은?

a. 해당 과제와 평가 조건에서 적은 label을 활용하는 데 도움이 됐다는 근거다.

b. 학습 label이 적을수록 모든 과제의 절대 성능이 높아진다는 근거다.

c. foundation model을 쓰면 새로운 과제에서 목표 label 없이 분류가 검증된다는 근거다.

d. 비교 방법과의 성능 차이가 다른 분류 과제에서도 같은 크기로 나타난다는 근거다.

e. label이 적은 한 조건에서 개선됐으므로 다른 모든 병원과 임상 과제에서도 같은 크기의 차이를 기대할 수 있다.

### 32. 무라벨 patch로 자기지도 pretraining한 feature extractor를 이용하고, 슬라이드 label로 MIL 예측기를 학습했다. 두 단계의 역할에 대한 설명으로 옳은 것은?

a. pretraining은 patch representation을 배우고, MIL 학습은 bag 결과와 patch 정보를 연결한다.

b. pretraining은 patch 진단 label을 만들고, MIL 학습은 그 label을 전문가 정답으로 쓴다.

c. pretraining은 환자 결과 label을 대체하고, MIL 학습은 임상 label 없이 결과를 검증한다.

d. pretraining은 슬라이드 결과를 patch에 복사하고, MIL 학습은 patch 정답으로 representation을 배운다.

e. pretraining이 bag별 임상 outcome을 학습하고, MIL은 각 patch를 가려 pixel을 복원한다.

### 33. spatial transcriptomics 데이터를 pathology image와 연결할 때 추가로 얻으려는 정보는?

a. 조직의 위치별 gene expression 분포

b. 환자의 시간별 치료 및 survival 기록

c. 조직의 위치별 H&E staining 색상 분포

d. 스캐너의 위치별 자동 초점 설정값

e. 위치 정보 없이 측정한 환자 평균 혈중 단백질 농도

### 34. 조직 image patch 하나에서 그 위치의 p개 gene expression level을 각각 예측한다. 이 과제의 입력과 출력으로 옳은 것은?

a. 입력: 위치별 p개 expression level / 출력: 환자의 tumor grade label

b. 입력: 위치별 p개 expression level / 출력: 해당 위치의 RGB 조직 patch

c. 입력: RGB 조직 patch / 출력: 해당 위치의 p개 gene sequence

d. 입력: RGB 조직 patch / 출력: 해당 위치의 p개 expression level vector

e. 입력: 한 위치의 p개 expression level / 출력: 그 위치의 tumor grade 하나

### 35. H&E image에서 gene expression을 예측한 결과에 대한 설명 중 적절하지 않은 것은?

a. 학습된 image·expression 관계를 이용해 형태 정보에서 분자 상태를 추정할 수 있다.

b. 모델이 출력한 expression 지도는 해당 조직에서 분자 실험으로 직접 측정한 값에 해당한다.

c. target별 예측 성능을 평가할 때 관측된 expression과 비교하는 검증이 필요하다.

d. 같은 모델에서도 gene에 따라 관측값과 예측값의 일치 정도가 다를 수 있다.

e. 다른 병원에서 얻은 H&E image로도 동일한 예측 성능이 나오는지는 별도로 평가할 수 있다.

### 36. 동일 표본에서 expression 예측과 관측값의 PCC가 gene A는 0.60, gene B는 0.23이었다. 해석으로 옳은 것은?

a. 이 표본에서 A의 expression을 가진 세포 중 60%를 정확하게 분류했다는 뜻이다.

b. A의 PCC가 더 높으므로 B의 예측 expression level이 관측값보다 작다는 뜻이다.

c. 이 표본에서 A의 예측·관측 상관이 B보다 높으며 target별 검증이 필요하다.

d. 두 PCC가 양수이므로 두 gene의 expression 지도에 같은 오차가 있다는 뜻이다.

e. PCC 차이가 0.37이므로 해당 표본에서 A의 절대 농도 오차도 B보다 정확히 0.37 낮다.

### 37. pathology image와 spatial transcriptomics를 결합하는 다중 모달 학습에서 H&E–ST 짝지은 데이터의 의미는?

a. image의 색상값과 transcriptome의 expression level을 같은 종류의 측정값으로 취급한다.

b. 서로 다른 조직의 image와 expression 자료를 임의로 짝지으면 동일한 위치 대응이 된다.

c. 조직의 대응 위치에 있는 image feature와 expression 측정값을 함께 제공한다.

d. 같은 환자의 image와 expression 자료를 얻으면 조직 위치의 대응은 무관하다.

e. 같은 환자의 자료면 조직 위치가 달라도 각 patch와 expression spot을 일대일 대응시킬 수 있다.

### 38. H&E–ST 다중 모달 모델에서 image와 expression의 일부를 가리고 복원하도록 pretraining했다. 이 목표의 설명으로 가장 적절한 것은?

a. 입력의 가린 위치를 expression level이 생물학적으로 0인 자리의 정답으로 학습한다.

b. 복원 오차를 해당 조직의 실제 gene expression level로 해석하도록 학습한다.

c. 가린 image·expression 정보를 복원하면서 두 모달과 공간 context의 representation을 학습한다.

d. H&E 복원 결과를 그 위치의 ST 측정 정답으로 대체해 학습한다.

e. image와 expression의 대응을 제거한 뒤 같은 병원인지 여부만 맞추도록 학습한다.

### 39. pathology AI가 신약 개발에 활용되는 흐름 중 각 단계의 결과와 의미를 옳게 연결한 것은?

a. pathology image의 patch 분할 → 후보 약물의 임상 유효성 확인

b. 모델의 관심 영역 산출 → 약물 mechanism of action의 실험적 입증

c. target 후보의 발견 → 해당 target 약물의 clinical trial 완료

d. image·임상 정보의 연관 분석 → 질환 관련 target 후보 탐색

e. image에서 후보 feature가 보이면 기능 시험 없이 약물 target과 임상 반응의 인과관계를 확정한다.

### 40. pathology AI heatmap에서 선택한 관심 영역을 laser로 분리해 후속 분석하는 연구의 목적은?

a. 모델이 주목한 조직을 분리해 환자의 survival 결과를 사전에 확정한다.

b. 모델이 주목한 조직을 분리해 세포·분자 특성과 target 후보를 조사한다.

c. 모델이 주목한 조직을 분리해 heatmap의 weight를 환자의 진단 label로 바꾼다.

d. 모델이 주목한 조직을 분리해 해당 약물의 임상 효과를 직접 측정한다.

e. heatmap의 색을 정량화해 실제 DNA sequence를 얻으므로 분리한 조직을 다시 분석할 필요가 없다.

---

**복합형 문항(41–50번).** 수업 중 퀴즈처럼 선지마다 서로 다른 기술·개념을 하나씩 다룬다. 틀린 설명 하나를 고른다.

### 41. 다음 조직 표본 준비·staining·스캔에 대한 설명 중 적절하지 않은 것은?

a. Frozen section은 FFPE보다 준비가 빠르지만, 동결과 section 제작 과정의 artifact에 더 취약하다.

b. FFPE에서 formalin fixation은 protein cross-linking으로 구조를 안정화하고, paraffin은 얇은 section 제작을 지지한다.

c. H&E에서 hematoxylin은 cytoplasm과 extracellular matrix를 분홍색으로, eosin은 핵을 청보라색으로 강조한다.

d. 전 슬라이드 스캐너의 TDI는 연속으로 움직이는 image의 이동에 동기화해 검출 신호를 누적한다.

e. TDI는 scan 이동에 맞춰 신호를 누적해 신호 획득에 도움을 줄 수 있다.

### 42. 다음 WSI 모델 구조에 대한 설명 중 적절하지 않은 것은?

a. Global context MIL의 Transformer는 그래프로 연결된 neighbor patch의 feature를 GNN으로 통합해 WSI embedding을 만든다.

b. Patch-level supervision은 patch를 입력으로 patch label을 학습하며, patch 예측을 모아 슬라이드 예측을 낼 수 있다.

c. MIL은 슬라이드를 입력으로 슬라이드 label을 학습하며, patch embedding을 aggregator로 모아 WSI embedding을 만든다.

d. Local context MIL은 patch를 그래프로 연결하고 GNN으로 인접 patch의 feature를 통합한 뒤 WSI embedding을 만든다.

e. WSI가 크므로 patch별 representation을 먼저 얻고 이후 slide 수준에서 통합할 수 있다.

### 43. 다음 pathology AI의 학습 방식에 대한 설명 중 적절하지 않은 것은?

a. supervised learning은 입력 데이터와 그에 대응하는 출력 label의 쌍으로 예측 함수를 학습한다.

b. weight를 동결한 fine-tuning에서는 pretraining 모델과 새 head를 함께 갱신한다.

c. self-supervised learning은 image의 가린 부분이나 함께 나타나는 다른 입력에서 학습 목표를 스스로 만든다.

d. MIL은 label이 붙은 bag을 이용하므로, 개별 instance의 label이 없어도 학습할 수 있다.

e. self-supervised pretraining은 후속 진단 label이 적을 때 활용할 초기 representation을 제공할 수 있다.

### 44. 다음 patch embedding aggregation에 대한 설명 중 적절하지 않은 것은?

a. Attention weight가 높은 patch는 pathologist가 직접 표시한 암 영역과 같다고 확정할 수 있다.

b. 평균·최댓값 aggregation은 학습되는 weight 없이 patch embedding을 모으는 non-learnable 방식이다.

c. Attention 기반 aggregation은 patch마다 weight를 계산하고, patch embedding의 가중합으로 슬라이드 vector를 만든다.

d. 강의자료의 attention MIL 예시는 aggregation한 슬라이드 vector에서 RNA-seq 값을 예측하는 구조로 제시된다.

e. 같은 patch embedding이라도 어떤 patch에 비중을 더 주는지에 따라 집계 결과가 달라질 수 있다.

### 45. 다음 self-supervised learning과 pathology foundation model에 대한 설명 중 적절하지 않은 것은?

a. Predictive learning의 예인 masked patch prediction은 가린 patch를 복원하는 reconstruction loss를 사용한다.

b. Contrastive learning의 예인 teacher–student alignment는 teacher와 student 경로가 만든 feature를 정렬한다.

c. pathology foundation model은 대규모 데이터와 self-supervised learning을 결합해 여러 후속 과제에 쓸 representation을 학습한다.

d. foundation model의 few-shot 비교 결과는 후속 분류기를 클래스당 label 0개로 학습한 성능을 보여 준다.

e. few-shot 성능 비교는 평가한 데이터 분포와 label 수를 함께 고려해 해석해야 한다.

### 46. 다음 공간 omics와 pathology image의 연결에 대한 설명 중 적절하지 않은 것은?

a. 공간 omics는 분자 측정값을 조직 안의 위치 정보와 연결해 함께 제공한다.

b. 다중 모달 pretraining에서 가린 ST spot은 그 위치의 RNA를 실험으로 제거한 자리다.

c. expression 예측 과제는 RGB patch를 입력으로 그 위치의 gene expression vector를 출력한다.

d. 같은 모델로 예측해도 gene마다 관측값과의 상관이 달라, target gene별 검증이 필요하다.

e. 서로 다른 modality의 정보가 같은 위치에서 얻어졌다면 그 대응을 학습 목표에 이용할 수 있다.

### 47. 다음 자료와 그 자료가 담은 정보의 연결 중 적절하지 않은 것은?

a. H&E image — 세포와 조직의 형태, 그리고 공간적 배치

b. spatial transcriptomics — 조직 위치별로 측정한 gene expression

c. H&E로 예측한 expression 지도 — 그 조직에서 분자 실험으로 측정한 관측값

d. 환자 임상 기록 — tumor grade, survival 일수처럼 모델의 출력 label이 되는 정보

e. H&E와 실제 expression 관측값의 비교 — 예측 map이 조직에서 얼마나 잘 맞는지 검증하는 데 활용

### 48. 다음 pathology AI와 신약 개발의 연결에 대한 설명 중 적절하지 않은 것은?

a. target 발굴 단계에서 AI는 multi-omics 분석이나 knowledge graph 구성 등에 활용될 수 있다.

b. pathology 슬라이드는 환자의 임상 정보와 연결돼 있어 질환 관련 target 후보를 찾는 자료가 될 수 있다.

c. XAI heatmap으로 고른 관심 영역을 정밀하게 분리하면 관련 세포와 분자 특성을 조사할 수 있다.

d. XAI로 고른 관심 영역을 정밀 분리하는 연구 방향은 임상 효과가 확인된 결과로 제시된다.

e. 예측과 관련된 조직 소견은 후보 선정에 단서를 줄 수 있지만 별도의 생물학 검증이 필요하다.

### 49. 다음 CNN의 설계 직관과 조직 context 모델링에 대한 설명 중 적절하지 않은 것은?

a. GNN은 각 patch를 edge로, patch 사이의 관계를 node로 representation해 조직 context를 모델링한다.

b. CNN의 spatial invariance는 물체의 위치가 달라도 같은 feature를 갖는다는 생각이다.

c. CNN의 local dependence는 물체의 feature가 멀리 떨어진 다른 물체의 영향을 덜 받는다는 생각이다.

d. 작은 patch만 보는 prognosis 예측은 같은 immune cell 소견이 염증인지 침윤인지 같은 조직 context를 구분하기 어렵다.

e. patch를 node로 둔 GNN은 인접 node의 feature를 집계해 주변 조직 정보를 포함시킬 수 있다.

### 50. 다음 pathology AI의 supervised learning 데이터에 대한 설명 중 적절하지 않은 것은?

a. supervised learning의 세 가지 핵심 요소는 입력 데이터, architecture, 출력 label이다.

b. patch 단위 암 annotation은 흩어진 작은 암보다 크게 뭉친 암에서 더 어렵고 시간이 많이 든다.

c. pathology 보관소의 슬라이드는 tumor 종류·grade·survival 일수 같은 환자 임상 정보와 연결돼 있다.

d. 임상 label이 붙은 데이터가 부족하다는 점은 label 없는 조직 image로 pretraining하는 동기가 된다.

e. 슬라이드 수준 label만 있는 데이터에서는 patch마다 암 여부의 정답이 주어지지는 않는다.

---

**다른 각도 반복 문항(51–61번).** 앞에서 다룬 핵심 개념을 적용·해석·오개념 교정의 각도로 다시 묻는다.

### 51. 한 학생이 WSI 모델을 "먼저 슬라이드 embedding을 만들고, 이를 나눠 각 patch embedding을 얻는다"고 설명했다. 강의 도식에 맞게 고친 설명은?

a. patch embedding을 먼저 만들고, aggregator가 이를 모아 슬라이드 embedding을 만든다.

b. 슬라이드 embedding을 먼저 만들고, feature extractor가 이를 나눠 patch embedding을 만든다.

c. 임상 label을 먼저 embedding하고, aggregator가 이를 각 patch의 embedding으로 복사한다.

d. patch embedding과 슬라이드 embedding은 서로 의존하지 않고 같은 단계에서 따로 만들어진다.

e. slide embedding과 patch embedding은 같은 vector이므로 aggregator 없이 예측 head로 넘긴다.

### 52. "24개월에 사망"이라는 결과가 붙은 WSI 안에 정상 간질로 보이는 patch가 있다. patch별 annotation은 없다. 이 patch에 대한 판단으로 옳은 것은?

a. 슬라이드 결과가 사망이므로 이 patch의 정답 label도 '사망'으로 정해진다.

b. 이 patch가 사망 결과와 어떻게 관련되는지는 슬라이드 label만으로 알 수 없다.

c. 정상 조직처럼 보이므로 이 patch가 결과에 기여하는 정도는 0으로 정해져 있다.

d. 이 patch에 전문가 annotation이 없으므로 이 WSI는 MIL 학습에 사용할 수 없다.

e. 정상처럼 보이는 patch에는 24개월 생존이 아닌 음성 사망 label을 부여할 수 있다.

### 53. 같은 feature extractor로 만든 patch embedding을 그대로 두고, 평균 aggregation을 attention aggregation으로 바꿨다. 이 변경으로 달라지는 것은?

a. 각 patch에서 extraction되는 patch embedding의 값

b. 학습에 사용하는 슬라이드 label의 종류

c. WSI를 나누는 patch의 크기와 개수

d. patch embedding을 슬라이드 embedding으로 모으는 방식

e. 고정해 둔 feature extractor의 encoder weight

### 54. pretraining 모델의 weight를 동결하고 새 projection head를 붙여, label이 적은 데이터로 분류를 학습한다. 이 학습 동안 값이 바뀌는 것은?

a. pretraining 모델 내부의 weight

b. pretraining 단계의 objective가 정한 목표값

c. 새 projection head의 weight

d. pretraining에 사용한 대규모 데이터셋의 image

e. pretraining에 쓴 data augmentation 설정

### 55. 다음 중 self-supervised learning의 학습 목표에 해당하는 것은?

a. pathologist가 patch마다 표시한 암 영역을 맞히는 것

b. 환자의 기록된 survival 일수를 WSI에서 예측하는 것

c. 같은 patch의 두 view feature를 서로 가깝게 만드는 것

d. 슬라이드에 붙은 tumor grade label을 분류하는 것

e. 병리 전문가가 붙인 암 등급을 각 patch의 지도 신호로 사용해 분류하는 것

### 56. H&E image로 예측한 expression 지도에서 gene X가 tumor 중심부에 높게 나타났다. 이 결과로 할 수 있는 진술로 가장 적절한 것은?

a. gene X가 tumor 중심부에서 높게 expression한다는 사실이 측정으로 확인됐다.

b. 모델 예측상 높게 나왔으므로, spatial transcriptomics 같은 관측값과 비교해 확인할 가설이다.

c. 예측 지도는 측정값과 같은 의미이므로 같은 조직에서 추가 실험을 할 필요가 없다.

d. 같은 모델의 예측이므로 다른 gene의 예측 지도도 X와 같은 신뢰도로 해석한다.

e. tumor 중심에서 예측값이 높아졌으므로 그 gene의 발현이 환자의 종양을 일으킨다는 인과관계가 확인됐다.

### 57. 어떤 gene의 예측 expression과 관측 expression 사이의 PCC가 높게 나왔다. 이 값만으로 말할 수 있는 것은?

a. 위치에 따라 예측값과 관측값이 함께 증가하고 감소하는 경향이 강하다.

b. 예측 expression level의 절댓값이 관측값과 같다.

c. 같은 모델로 예측한 다른 gene도 PCC가 높게 나온다.

d. 예측값과 관측값의 차이가 위치마다 작다.

e. 예측 expression의 평균이 관측 평균보다 높다.

### 58. 연구자 A는 서로 붙어 있는 조직 영역 사이의 관계를, 연구자 B는 멀리 떨어진 영역까지 포함한 슬라이드 전체의 관계를 모델링하려 한다. 강의자료의 예에 맞는 구조 연결은?

a. A — Transformer(global context) / B — GNN(local context)

b. A — 평균 aggregation / B — 최댓값 aggregation

c. A — GNN(local context) / B — Transformer(global context)

d. A — patch-level CNN 분류 / B — GNN(local context)

e. A — 각 patch를 독립 분류하는 head / B — 한 인접 영역에 대해서만 집계하는 GNN

### 59. H&E 슬라이드에서 분홍색이 넓게 퍼진 영역과 청보라색 점이 빽빽한 영역이 보인다. 해석으로 가장 적절한 것은?

a. 분홍색은 핵이 많은 곳, 청보라색 점은 extracellular matrix가 뭉친 곳이다.

b. 분홍색 영역은 특정 gene의 expression이 높은 곳으로 해석할 수 있다.

c. 청보라색 점은 embedding 후 남은 paraffin이 staining된 곳이다.

d. 분홍색은 cytoplasm·extracellular matrix가 많은 곳, 청보라색 점은 핵이 모인 곳이다.

e. 분홍색은 epithelial nucleus, 청보라색은 염색된 matrix를 넓게 나타낸다.

### 60. 병원에 보관된 FFPE 슬라이드로 RNA 분석을 하려 한다. 강의자료에 비추어 고려할 점으로 옳은 것은?

a. paraffin embedding이 RNA fragmentation을 복구하므로 분자 분석이 Frozen보다 쉽다.

b. FFPE는 형태 보존이 나빠 조직 안의 위치 정보를 활용할 수 없다.

c. fixation 과정의 cross-linking과 fragmentation이 분자 분석을 어렵게 할 수 있다.

d. formalin fixation이 nucleic acid의 양을 늘려 분석 신호가 강해진다.

e. FFPE의 RNA가 일부 분해돼도 조직의 morphology가 잘 남아 있으면 intact RNA 농도도 같다고 본다.

### 61. MIL을 열쇠 bag에 비유했다. 방에 들어갈 수 있는 bag과 없는 bag이 주어지지만, 어느 열쇠가 맞는지는 알려 주지 않는다. pathology WSI에 대응시킨 것으로 옳은 것은?

a. bag — patch / 열쇠 — 슬라이드 / 출입 가능 여부 — patch label

b. bag — 슬라이드 / 열쇠 — patch / 출입 가능 여부 — 슬라이드 label

c. bag — 슬라이드 / 열쇠 — patch / 출입 가능 여부 — 열쇠마다 붙은 patch label

d. bag — 환자 집단 / 열쇠 — 슬라이드 / 출입 가능 여부 — label 없음

e. bag — 조직 영역의 좌표 / 열쇠 — 슬라이드의 survival label / 출입 가능 여부 — patch별 정답

## 정답표

| 문항 | 정답 | 문항 | 정답 | 문항 | 정답 | 문항 | 정답 |
|---|---|---|---|---|---|---|---|
| 1 | b | 11 | c | 21 | a | 31 | a |
| 2 | b | 12 | d | 22 | c | 32 | a |
| 3 | c | 13 | b | 23 | a | 33 | a |
| 4 | b | 14 | d | 24 | d | 34 | d |
| 5 | a | 15 | b | 25 | d | 35 | b |
| 6 | c | 16 | c | 26 | d | 36 | c |
| 7 | d | 17 | a | 27 | a | 37 | c |
| 8 | a | 18 | c | 28 | d | 38 | c |
| 9 | b | 19 | b | 29 | d | 39 | d |
| 10 | c | 20 | b | 30 | a | 40 | b |
| 41 | c | 42 | a | 43 | b | 44 | a |
| 45 | d | 46 | b | 47 | c | 48 | d |
| 49 | a | 50 | b | 51 | a | 52 | b |
| 53 | d | 54 | c | 55 | c | 56 | b |
| 57 | a | 58 | c | 59 | d | 60 | c |
| 61 | b |   |   |   |   |   |   |

## 해설

각 해설의 근거는 10/22 강의자료의 물리적 쪽수다. 전 구간 녹음이 없어 설명 시각은 확인할 수 없다.

**1. b**

**정답 선지:** tumor 주변의 immune cell 배치에 관한 형태학적 단서

형태와 neighbor 관계는 tumor microenvironment의 단서를 제공한다. expression level·survival 기간·nucleic acid 손상은 image만으로 직접 측정한 값이 아니다.

**근거:** 10/22 슬라이드 p.3–4 · 전사본 없음.

**2. b**

**정답 선지:** dehydration → clearing → embedding → section 제작 → staining

전체 순서는 fixation, dehydration, clearing, embedding, section 제작, staining이다. embedding은 얇은 section을 만들기 위한 지지를 제공하므로 section 제작보다 앞선다. clearing과 embedding의 순서도 구분한다.

**근거:** 10/22 슬라이드 p.5–6 · 전사본 없음.

**3. c**

**정답 선지:** formalin fixation은 protein cross-linking을 줄여 nucleic acid 분석을 쉽게 하는 처리다.

formalin fixation은 cross-linking을 형성해 조직 구조를 안정화한다. FFPE의 cross-linking과 nucleic acid fragmentation은 오히려 분자 분석에 부담이 될 수 있다. paraffin의 기계적 지지와 fixation의 화학적 작용을 구별한다.

**근거:** 10/22 슬라이드 p.6–7 · 전사본 없음.

**4. b**

**정답 선지:** Frozen을 고려하되 동결과 section 제작으로 생기는 형태 변형을 살핀다.

Fresh frozen은 일반적으로 준비가 빠르고 nucleic acid 보존에 유리하지만 동결·section artifact에 취약하다. FFPE는 형태 보존의 장점이 있는 대신 cross-linking·fragmentation이 분자 분석을 어렵게 할 수 있다. 목적에 따른 상대적 장단점이지 한 방식의 전면적 우열이 아니다.

**근거:** 10/22 슬라이드 p.5–7 · 전사본 없음.

**5. a**

**정답 선지:** Hematoxylin — 핵·청보라색 / Eosin — cytoplasm과 extracellular matrix·분홍색

Hematoxylin은 핵을 청색·보라색으로, eosin은 cytoplasm과 extracellular matrix를 분홍색으로 강조한다. 구조를 대비시키는 staining이며 특정 gene의 expression을 직접 정량하는 색 표지가 아니다.

**근거:** 10/22 슬라이드 p.8 · 전사본 없음.

**6. c**

**정답 선지:** AutoFocus: 영역별 초점 조절 / line scanning: 이동 중 선 image 획득 / TDI: 이동에 동기화한 신호 누적

AutoFocus는 초점, line scanning은 연속 이동 중 선 image 획득, TDI는 이동에 맞춘 신호 누적을 담당한다.

**근거:** 10/22 슬라이드 p.10 · 전사본 없음.

**7. d**

**정답 선지:** patch 수가 많고 흩어진 작은 암은 표시하기 어려워 전문가 annotation 부담이 크다.

슬라이드는 patch 단위 supervised learning의 어려움으로, 한 슬라이드의 patch가 1만~10만 개에 이르고 크게 뭉친 암은 표시하기 쉽지만 흩어진(sparse) 암은 어렵다는 점을 든다. 크기 비교를 거꾸로 쓴 선지에 주의한다. patch label은 환자 survival 기록에서 자동으로 생기지 않으며(p.25), patch-level 모델도 patch 예측을 aggregator로 모아 슬라이드 예측을 낼 수 있다(p.22 도식).

**근거:** 10/22 슬라이드 p.22–24 · 전사본 없음.

**8. a**

**정답 선지:** 정량화한 패턴 가운데 어떤 것이 임상적으로 유의미한 정보를 주는지 학습한다.

p.12는 computational pathology가 조직 패턴을 정량화한 뒤, 그 패턴 중 어떤 것이 임상적으로 의미 있는지 배우는 것을 다음 과제로 제시한다. 패턴 개수를 늘리는 것만으로 임상적 유용성이 생기지 않고, 정량값을 판독 없이 진단으로 확정하는 것은 과장이다. 원격 판독·공유는 디지털화 자체의 이점(p.9)이지 정량화 이후의 과제가 아니다.

**근거:** 10/22 슬라이드 p.9,12 · 전사본 없음.

**9. b**

**정답 선지:** 입력 — H&E image / 구조 — 정보를 처리하는 neural network / 출력 label — tumor grade

입력은 정보의 원천, architecture는 그 정보를 처리·학습하는 계산 구조, 출력 label은 목표 정답이다. 같은 image도 tumor 종류·grade·survival 등 무엇을 목표로 두느냐에 따라 다른 예측 과제로 연결된다.

**근거:** 10/22 슬라이드 p.14–15,18–20 · 전사본 없음.

**10. c**

**정답 선지:** 물체가 이동해도 feature를 알아보고, 가까운 영역의 관계를 활용하려는 생각이다.

공간적 위치 변화에도 공통 feature를 인식하려는 직관과, 국소 관계를 활용하는 직관이다. 모든 CNN의 완벽한 위치 불변성을 보장한다는 뜻은 아니다. 조직의 장거리 context까지 국소 처리만으로 해결된다고 확대하지 않는다.

**근거:** 10/22 슬라이드 p.16–17 · 전사본 없음.

**11. c**

**정답 선지:** survival 결과가 슬라이드에 연결되므로 각 patch의 기여는 학습으로 추정해야 한다.

환자·슬라이드 수준 결과는 patch별 조직 정답이나 결과에 대한 기여도를 직접 알려주지 않는다. patch 분할과 label 생성은 다른 과정이다.

**근거:** 10/22 슬라이드 p.21,25,29 · 전사본 없음.

**12. d**

**정답 선지:** patch 분할 → patch feature extraction → 슬라이드 representation aggregation → 결과 예측

공통 도식은 patch의 feature를 수치 representation으로 만든 뒤 이를 슬라이드 representation으로 aggregation하고, 그 representation에서 목표 결과를 예측하는 흐름이다. patch feature extraction과 슬라이드 수준 통합의 선후 관계를 구분한다.

**근거:** 10/22 슬라이드 p.21,27 · 전사본 없음.

**13. b**

**정답 선지:** WSI 한 장이 수십억 pixel에 이를 만큼 커서 작은 단위로 처리해야 하기 때문이다.

p.11은 WSI 한 장이 수십억 pixel에 이른다고 하고, p.21은 224×224~1024×1024 patch에서 feature를 extraction하는 흐름을 보여 준다. 슬라이드에 "이유"가 문장으로 적혀 있지는 않으므로 두 쪽을 연결한 해석이다. patch 분할은 label을 만들지 않고(p.25), staining 차이를 없애지 않으며(p.8), patch 사이 관계는 오히려 GNN·Transformer로 따로 모델링해야 한다(p.30–32).

**근거:** 10/22 슬라이드 p.11,21 · 전사본 없음.

**14. d**

**정답 선지:** Aggregator는 각 patch의 pixel에서 feature를 extraction해 patch별 vector를 만드는 부분이다.

pixel에서 patch vector를 만드는 부분은 feature extractor다. Aggregator는 이미 얻은 여러 patch representation을 통합한다. 그 다음 predictor가 목표값으로 연결한다. 좋은 aggregator와 좋은 feature extractor를 만드는 문제도 구분된다.

**근거:** 10/22 슬라이드 p.21,27,33 · 전사본 없음.

**15. b**

**정답 선지:** staining 조건이 image 외관을 바꿀 수 있어 점수 차이를 생물학적 차이와 구분해 조사한다.

슬라이드는 staining 조건에 따라 image 외관이 달라질 수 있다고 명시한다. 따라서 주어진 색·점수 차이만으로 생물학적 차이를 확정할 수 없다. 같은 staining 이름, 임상 label 기반 학습, 수치 representation으로의 변환 중 어느 것도 staining 영향이 제거됐음을 입증하지 않는다. 이는 입력 조건의 의미를 적용한 가상 상황이다.

**근거:** 10/22 슬라이드 p.8(staining 조건이 외관에 영향) · 전사본 없음 · 이 내용을 확장한 적용 문항.

**16. c**

**정답 선지:** 같은 image 입력을 서로 다른 임상 출력 label과 연결해 다른 예측 과제가 된다.

p.19–20은 pathology 슬라이드가 tumor 종류·grade·survival 일수 같은 환자 임상 정보(output)와 짝지어 있어, 같은 image로 다양한 예측 과제를 만들 수 있다고 설명한다. 바뀌는 것은 출력 label이지 입력 staining이 아니다. survival 일수는 image에서 측정하는 값이 아니라 임상 기록에서 오는 label이다.

**근거:** 10/22 슬라이드 p.15,19–20 · 전사본 없음.

**17. a**

**정답 선지:** Bag — 슬라이드 / Instance — patch / supervision 신호 — 슬라이드 진단

이 강의의 MIL 도식에서는 patch들이 한 슬라이드 bag에 속한다. 각 patch의 정답이 없어도 bag label을 이용한다. 따라서 MIL을 임상 label까지 없는 학습으로 설명하면 틀린다.

**근거:** 10/22 슬라이드 p.26–27 · 전사본 없음.

**18. c**

**정답 선지:** 슬라이드 진단 label을 사용하므로 각 patch의 진단 정답도 학습 전에 알려져 있다.

MIL은 bag의 label이 알려졌다는 것과 개별 항목의 label이 알려졌다는 것을 구별한다. 슬라이드 진단이 주어져도 어떤 patch가 중요한지 직접 알려지지는 않는다. 전체에 supervision 신호가 있다는 점에서 무라벨 학습과도 다르다.

**근거:** 10/22 슬라이드 p.25–27 · 전사본 없음.

**19. b**

**정답 선지:** patch representation에 weight를 주어 슬라이드 representation을 구성한다.

Attention 기반 aggregation은 patch representation의 기여를 다르게 하여 슬라이드 embedding을 만든다. weight를 patch의 전문가 정답이나 임상 결과 측정값과 동일시하지 않는다.

**근거:** 10/22 슬라이드 p.28 · 전사본 없음.

**20. b**

**정답 선지:** patch feature와 주변 patch의 공간 관계를 함께 반영한다.

국소 모양에 더해 주변 조직과의 관계를 고려하면 context 차이를 반영할 수 있다. 제시된 결과만으로 특정 immune cell이 언제나 좋은 또는 나쁜 prognosis를 뜻한다고 정할 수 없다.

**근거:** 10/22 슬라이드 p.29–30 · 전사본 없음.

**21. a**

**정답 선지:** 연결된 neighbor node의 feature를 aggregation해 대상 node의 representation을 갱신한다.

GNN은 node와 edge로 관계를 representation하며 연결된 neighbor의 feature를 모아 node representation을 갱신할 수 있다. 임상 label을 neighbor의 관측 feature로 바꾸는 절차가 아니다.

**근거:** 10/22 슬라이드 p.30–31 · 전사본 없음.

**22. c**

**정답 선지:** 여러 patch representation 사이의 관계를 통합해 슬라이드 representation을 만든다.

Transformer 도식은 patch representation의 interaction을 이용해 넓은 조직 context를 통합한다. 임상 label이 patch별 전문가 정답으로 변하는 것은 아니다.

**근거:** 10/22 슬라이드 p.30,32 · 전사본 없음.

**23. a**

**정답 선지:** MIL에 GNN을 결합하면 patch별 정답 label로 인접 조직 context를 학습할 수 있다.

GNN을 이용한 관계 모델링과 슬라이드 수준의 MIL supervision은 함께 사용할 수 있다. GNN의 결합 자체가 patch별 정답을 요구하는 것은 아니다. 자료 p.22·30은 local-context MIL과 global-context MIL을 나란히 제시한다.

**근거:** 10/22 슬라이드 p.22,30 · 전사본 없음.

**24. d**

**정답 선지:** patch의 유용한 representation을 배우도록 feature extractor의 학습을 개선한다.

feature extractor는 patch에 담긴 정보를 수치 representation으로 만드는 부분이다. Attention weight, aggregation 방식, neighbor 통합을 바꾸는 것은 주로 representation들을 모으거나 관계를 다루는 개선이다. 두 문제는 함께 개선할 수 있지만 역할을 구별해야 한다.

**근거:** 10/22 슬라이드 p.28,30,33–35 · 전사본 없음.

**25. d**

**정답 선지:** image 자체로 만든 목표로 feature를 학습한 후 임상 label로 후속 예측을 학습한다.

자기지도 pretraining은 image로부터 학습 목표를 만들어 representation을 얻고, 후속 단계에서 임상 label을 이용한다. pretraining 자체가 환자의 survival 결과를 측정하지는 않는다.

**근거:** 10/22 슬라이드 p.33–36 · 전사본 없음.

**26. d**

**정답 선지:** feature extractor와 새 분류 head의 weight를 함께 갱신하는 설정이다.

문제에서 동결을 명시했으므로 기존 feature extractor weight는 갱신하지 않는다. 새 head를 학습하는 transfer 활용이다. p.35가 후속 단계를 fine-tuning이라고 표시하더라도 그림의 구체적 조건은 weights frozen이다. 전체 미세조정을 일반적으로 불가능하다고 말하는 것은 아니다.

**근거:** 10/22 슬라이드 p.35 · 전사본 없음.

**27. a**

**정답 선지:** self-supervised learning은 image에서 만든 예측 목표를 사용하고, supervised learning은 제공된 진단 label을 사용할 수 있다.

self-supervised learning은 image의 일부나 관측 사이 관계에서 학습 목표를 만든다. supervised learning은 진단 같은 제공된 목표를 사용할 수 있으며 supervision 단위는 과제에 따라 달라진다.

**근거:** 10/22 슬라이드 p.36–38 · 전사본 없음.

**28. d**

**정답 선지:** (가)는 sample 내부 정보 예측, (나)는 서로 다른 view의 representation 관계 학습이다.

가려진 정보의 예측은 predictive learning, view 사이의 representation 관계 학습은 contrastive learning의 직관과 연결된다. 둘 다 사람의 임상 정답을 patch마다 붙이는 방식과 구별된다. 서로 다른 자기지도 목표를 결합할 수도 있다.

**근거:** 10/22 슬라이드 p.37–38 · 전사본 없음.

**29. d**

**정답 선지:** Teacher는 각 patch의 진단 정답을 사람이 직접 입력하는 annotation 담당자를 뜻한다.

이 맥락의 teacher는 사람이 아니라 기준 representation을 제공하는 모델이다. 도식은 teacher–student representation 정렬(alignment loss, contrastive learning 쪽)과 masked patch prediction(reconstruction loss, predictive learning 쪽)을 대비한다.

**근거:** 10/22 슬라이드 p.38 · 전사본 없음.

**30. a**

**정답 선지:** 대규모 image에서 배운 공통 representation을 적은 label을 가진 과제에도 활용하기 위해서다.

foundation model은 대규모 데이터에서 학습한 representation을 여러 과제에 transfer한다. 후속 목표와 성능 검증을 없애거나 한 과제의 label을 다른 과제의 정답으로 보장하지 않는다.

**근거:** 10/22 슬라이드 p.39–41 · 전사본 없음.

**31. a**

**정답 선지:** 해당 과제와 평가 조건에서 적은 label을 활용하는 데 도움이 됐다는 근거다.

Few-shot 비교는 정해진 과제·label 수·평가 조건에서의 근거다. 모든 과제에 대한 우월성이나 label의 불필요성을 보장하지 않는다. 실제로 p.40의 네 panel은 과제마다 방법 간 격차가 다르다(예: BRCA 세분류 panel은 상자들이 많이 겹친다). 서로 다른 panel의 성능 척도도 정의를 확인하지 않고 직접 비교하면 안 된다.

**근거:** 10/22 슬라이드 p.40 · 전사본 없음.

**32. a**

**정답 선지:** pretraining은 patch representation을 배우고, MIL 학습은 bag 결과와 patch 정보를 연결한다.

self-supervised learning의 목표 생성 방식과 MIL의 bag 수준 supervision은 함께 사용할 수 있다. pretraining으로 유용한 representation을 얻고 슬라이드 label로 후속 예측을 배우는 역할 분담이다. 어느 단계도 임상 결과를 직접 측정하거나 보장하는 것은 아니다.

**근거:** 10/22 슬라이드 p.26–27,33–39 · 전사본 없음.

**33. a**

**정답 선지:** 조직의 위치별 gene expression 분포

spatial transcriptomics는 gene expression 측정값을 조직의 위치와 연결한다. H&E 색상은 형태 image이고 survival 기록은 환자 단위 임상 정보다.

**근거:** 10/22 슬라이드 p.42–44 · 전사본 없음.

**34. d**

**정답 선지:** 입력: RGB 조직 patch / 출력: 해당 위치의 p개 expression level vector

p.44의 과제는 RGB pathology image patch를 입력으로 하여 해당 위치의 gene expression vector를 예측한다. 역방향 예측, DNA sequence, tumor grade는 이 문제의 출력이 아니다.

**근거:** 10/22 슬라이드 p.44 · 전사본 없음.

**35. b**

**정답 선지:** 모델이 출력한 expression 지도는 해당 조직에서 분자 실험으로 직접 측정한 값에 해당한다.

모델 출력은 예측값이고 공간 omics 실험의 관측값과 구별해야 한다. 두 값의 관계가 유용할 수 있어도 서로 동일한 측정 과정은 아니다. 특히 gene별 성능 차이가 있어 target별 확인이 필요하다.

**근거:** 10/22 슬라이드 p.44–45 · 전사본 없음.

**36. c**

**정답 선지:** 이 표본에서 A의 예측·관측 상관이 B보다 높으며 target별 검증이 필요하다.

PCC는 상관계수이며 백분율 정답률이 아니다. 상관의 크기만으로 예측량의 과대·과소 방향이나 같은 크기의 오차를 알 수도 없다. 숫자는 문제에 제시한 조건이고, 평가 목표는 gene별 차이와 지표의 해석이다.

**근거:** 10/22 슬라이드 p.45 · 전사본 없음.

**37. c**

**정답 선지:** 조직의 대응 위치에 있는 image feature와 expression 측정값을 함께 제공한다.

짝지은 데이터는 조직의 대응 위치에서 H&E 형태와 ST expression을 연결한다. 환자가 같다는 사실만으로 모든 위치가 자동 대응되거나 두 모달의 측정량이 동일해지는 것은 아니다.

**근거:** 10/22 슬라이드 p.46 · 전사본 없음.

**38. c**

**정답 선지:** 가린 image·expression 정보를 복원하면서 두 모달과 공간 context의 representation을 학습한다.

Masking은 학습 입력을 일부 숨기는 조작이고 reconstruction은 그 정보를 맞히는 목표다. 조직에서 gene expression을 실제 제거하는 실험이 아니다. p.46은 모달별 인코더·공간 인코더·모달별 디코더를 연결한 pretraining 도식을 보여 주며 임상 유효성의 확정 결과를 뜻하지 않는다.

**근거:** 10/22 슬라이드 p.46 · 전사본 없음.

**39. d**

**정답 선지:** image·임상 정보의 연관 분석 → 질환 관련 target 후보 탐색

조직 형태와 임상 정보를 결합하면 질환 관련 세포나 target 후보를 찾는 단서가 된다. target 발굴·mechanism of action 검증·clinical trial은 서로 다른 단계이며 하나의 결과로 다른 단계의 성과를 입증하지 않는다.

**근거:** 10/22 슬라이드 p.52–54 · 전사본 없음.

**40. b**

**정답 선지:** 모델이 주목한 조직을 분리해 세포·분자 특성과 target 후보를 조사한다.

XAI 기반 영역 선택과 정밀 분리를 연결해 관련 세포와 분자 특성을 조사한다. Heatmap이나 분리만으로 임상 효과, survival 결과 또는 약물 mechanism of action이 확정되는 것은 아니다.

**근거:** 10/22 슬라이드 p.54 · 전사본 없음.

**41. c**

**정답 선지:** H&E에서 hematoxylin은 cytoplasm과 extracellular matrix를 분홍색으로, eosin은 핵을 청보라색으로 강조한다.

두 염색제의 역할을 뒤바꾼 선지다. Hematoxylin은 핵을 청보라색으로, eosin은 cytoplasm과 extracellular matrix를 분홍색으로 강조한다. 나머지 선지는 Frozen과 FFPE의 비교(p.7), fixation과 embedding의 역할(p.6), TDI의 기능(p.10)을 그대로 옮긴 설명이다.

**근거:** 10/22 슬라이드 p.6–8, 10 · 전사본 없음.

**42. a**

**정답 선지:** Global context MIL의 Transformer는 그래프로 연결된 neighbor patch의 feature를 GNN으로 통합해 WSI embedding을 만든다.

인접 patch를 그래프로 연결해 통합하는 것은 local context MIL(GNN)이다. Global context MIL은 Transformer로 patch embedding 전체 사이의 interaction을 모델링하며, 멀리 떨어진 영역까지 통합한다(p.32). p.22는 patch-level supervision, MIL, local context MIL, global context MIL을 입력·출력·architecture로 나란히 비교한다.

**근거:** 10/22 슬라이드 p.22, 30–32 · 전사본 없음.

**43. b**

**정답 선지:** weight를 동결한 fine-tuning에서는 pretraining 모델과 새 head를 함께 갱신한다.

"weight를 동결한다"는 조건과 "함께 갱신한다"는 꼬리가 서로 모순된다. p.35의 fine-tuning 단계에서 pretraining 모델은 weights frozen으로 표시되고, 새로 학습하는 것은 new projection head다. 동결하지 않고 전체를 미세조정하는 방법도 있지만, 이 선지는 동결 조건을 스스로 제시했으므로 틀린 설명이다.

**근거:** 10/22 슬라이드 p.14, 26, 35–36 · 전사본 없음.

**44. a**

**정답 선지:** Attention weight가 높은 patch는 pathologist가 직접 표시한 암 영역과 같다고 확정할 수 있다.

Attention weight는 슬라이드 label을 맞히도록 학습된 모델이 patch마다 다르게 준 기여도이지, 전문가 annotation이 아니다. 해석의 단서는 될 수 있지만 암 영역이라고 확정하려면 별도의 확인이 필요하다. p.22 범례는 평균·최댓값을 non-learnable, attention 기반을 learnable aggregation으로 구분하고, p.28은 attention 가중합으로 만든 슬라이드 vector에서 RNA-seq을 예측하는 예를 보여 준다.

**근거:** 10/22 슬라이드 p.22, 28 · 전사본 없음.

**45. d**

**정답 선지:** foundation model의 few-shot 비교 결과는 후속 분류기를 클래스당 label 0개로 학습한 성능을 보여 준다.

p.40의 가로축은 "클래스당 학습 label 수"(1~32)다. 즉 적은 수의 label로 학습한 결과이지, label 없이 학습한 결과가 아니다. Masked patch prediction(reconstruction loss)과 teacher–student alignment(alignment loss)는 p.38에서 predictive learning과 contrastive learning의 예로 제시된다.

**근거:** 10/22 슬라이드 p.37–40 · 전사본 없음.

**46. b**

**정답 선지:** 다중 모달 pretraining에서 가린 ST spot은 그 위치의 RNA를 실험으로 제거한 자리다.

Masking은 학습 입력의 일부를 계산상 숨기는 조작이고, 모델은 숨긴 정보를 복원하도록 학습한다(p.46의 masked pretraining). 조직에서 RNA를 제거하는 실험이 아니다. p.43은 공간 omics가 분자 측정을 위치와 연결한다는 점을, p.44는 RGB patch에서 expression vector를 예측하는 과제를, p.45는 gene마다 예측 정확도가 다르다는 점을 보여 준다.

**근거:** 10/22 슬라이드 p.43–46 · 전사본 없음.

**47. c**

**정답 선지:** H&E로 예측한 expression 지도 — 그 조직에서 분자 실험으로 측정한 관측값

예측 expression 지도는 image와 expression의 관계를 학습한 모델의 출력이며, spatial transcriptomics 실험으로 얻은 관측값과 구별해야 한다. p.45가 관측 지도와 예측 지도를 나란히 놓고 PCC로 비교하는 것 자체가 둘이 다르다는 뜻이다. 다른 선지는 H&E(형태, p.3–4), spatial transcriptomics(위치별 expression, p.43), 임상 기록(출력 label, p.19)의 역할을 맞게 연결했다.

**근거:** 10/22 슬라이드 p.3–4, 19, 43–45 · 전사본 없음.

**48. d**

**정답 선지:** XAI로 고른 관심 영역을 정밀 분리하는 연구 방향은 임상 효과가 확인된 결과로 제시된다.

p.52는 target 발굴부터 신약 탐색, preclinical·clinical trial, 승인, 시판 후 감시까지 모든 단계에 AI 활용 예를 붙여 놓았다. 제목도 "AI can accelerate every step"이다. p.53은 pathology 슬라이드를 target의 풍부한 자료로, p.54는 XAI 기반 관심 영역 선택과 정밀 분리를 연결하는 연구 방향으로 제시한다. 다만 p.54는 강의자가 소개한 자기 연구 계획이며, 임상 효과를 입증한 결과는 아니다.

**근거:** 10/22 슬라이드 p.52–54 · 전사본 없음.

**49. a**

**정답 선지:** GNN은 각 patch를 edge로, patch 사이의 관계를 node로 representation해 조직 context를 모델링한다.

Node와 edge를 뒤바꾼 선지다. patch가 node이고, patch 사이의 연결(관계)이 edge다(p.31). CNN의 두 직관은 p.17의 정의를 옮긴 것이다. p.29는 같은 immune cell 소견이 염증(나쁜 prognosis)일 수도 있고 침윤(좋은 prognosis)일 수도 있어, 작은 patch만으로는 판단이 어렵다는 예를 보여 준다.

**근거:** 10/22 슬라이드 p.17, 29–31 · 전사본 없음.

**50. b**

**정답 선지:** patch 단위 암 annotation은 흩어진 작은 암보다 크게 뭉친 암에서 더 어렵고 시간이 많이 든다.

난이도의 대소를 뒤집은 선지다. p.24는 크게 뭉친 암은 annotation하기 쉽고 흩어진(sparse) 암은 어렵다고 한다. 나머지 선지는 supervised learning의 세 요소(p.15), pathology 보관소와 임상 정보의 연결(p.19), label 부족이 pretraining의 동기라는 점(p.34)을 맞게 옮겼다.

**근거:** 10/22 슬라이드 p.15, 19, 24, 34 · 전사본 없음.

**51. a**

**정답 선지:** patch embedding을 먼저 만들고, aggregator가 이를 모아 슬라이드 embedding을 만든다.

강의 도식의 흐름은 patch → feature extractor → patch embedding → aggregator → 슬라이드 embedding → 결과 예측이다. 슬라이드 embedding은 patch embedding에 의존하므로 두 embedding이 따로 만들어진다는 설명도 맞지 않는다. 임상 label은 학습 목표이지 embedding을 만드는 입력이 아니다.

**근거:** 10/22 슬라이드 p.21, 27 · 전사본 없음.

**52. b**

**정답 선지:** 이 patch가 사망 결과와 어떻게 관련되는지는 슬라이드 label만으로 알 수 없다.

p.25는 환자 결과(예: 24개월 사망, Grade 4)가 주어졌을 때 "각 patch의 label은 무엇인가?"를 문제로 제기한다. 슬라이드 label을 patch에 그대로 복사할 수도 없고, 보이는 모양만으로 기여도를 0이라고 정할 수도 없다. patch annotation이 없는 상황이 바로 MIL을 쓰는 이유이므로, 이 WSI도 MIL 학습에 쓸 수 있다.

**근거:** 10/22 슬라이드 p.25–27 · 전사본 없음.

**53. d**

**정답 선지:** patch embedding을 슬라이드 embedding으로 모으는 방식

feature extractor를 바꾸지 않았으므로 patch embedding 값은 그대로이고, 바뀐 것은 aggregator다. 평균 aggregation은 모든 patch를 같은 비중으로, attention aggregation은 patch마다 다른 weight로 모은다(p.22 범례, p.28). label과 patch 크기는 이 변경과 무관하다.

**근거:** 10/22 슬라이드 p.21–22, 28 · 전사본 없음.

**54. c**

**정답 선지:** 새 projection head의 weight

동결한 pretraining 모델의 weight는 바뀌지 않는다. pretraining의 objective와 데이터셋은 이미 끝난 pretraining 단계에 속하며, fine-tuning 단계에서는 새 head가 fine-tuning objective에 맞게 학습된다.

**근거:** 10/22 슬라이드 p.35 · 전사본 없음.

**55. c**

**정답 선지:** 같은 patch의 두 view feature를 서로 가깝게 만드는 것

self-supervised learning은 image 자체에서 학습 목표를 만든다. 같은 원본에서 만든 두 view의 feature를 맞추는 것이 그 예다(p.37–38). 암 영역 annotation, survival 일수, tumor grade는 모두 사람이나 임상 기록이 제공한 label이므로 supervised learning의 목표에 해당한다.

**근거:** 10/22 슬라이드 p.36–38 · 전사본 없음.

**56. b**

**정답 선지:** 모델 예측상 높게 나왔으므로, spatial transcriptomics 같은 관측값과 비교해 확인할 가설이다.

예측 지도는 측정이 아니므로 "측정으로 확인됐다"고 할 수 없다. p.45가 보여 주듯 gene마다 예측과 관측의 일치 정도가 다르므로, 한 gene의 결과를 다른 gene에 그대로 generalization할 수도 없다.

**근거:** 10/22 슬라이드 p.44–45 · 전사본 없음.

**57. a**

**정답 선지:** 위치에 따라 예측값과 관측값이 함께 증가하고 감소하는 경향이 강하다.

PCC(Pearson 상관계수)는 두 값이 선형적으로 함께 변하는 정도를 나타낸다. 예측값 전체가 관측값보다 일정하게 크거나 작아도 PCC는 높을 수 있으므로, PCC만으로 절댓값이 같다거나 오차가 작다고 할 수 없다. 다른 gene의 PCC도 따로 확인해야 한다(p.45).

**근거:** 10/22 슬라이드 p.45 · 전사본 없음 · PCC의 일반적 정의를 적용한 해설.

**58. c**

**정답 선지:** A — GNN(local context) / B — Transformer(global context)

강의자료는 인접 patch의 관계를 GNN으로 통합하는 구조를 local context MIL로, patch 전체의 interaction을 Transformer로 모델링하는 구조를 global context MIL로 제시한다. 평균·최댓값 aggregation은 patch 사이의 관계를 모델링하지 않는다. 다른 구조로도 이런 관계를 다룰 수 있으므로, 이 문항은 "강의자료의 예"를 기준으로 한다.

**근거:** 10/22 슬라이드 p.22, 30–32 · 전사본 없음.

**59. d**

**정답 선지:** 분홍색은 cytoplasm·extracellular matrix가 많은 곳, 청보라색 점은 핵이 모인 곳이다.

Hematoxylin은 핵을 청보라색으로, eosin은 cytoplasm과 extracellular matrix를 분홍색으로 강조한다. H&E는 구조를 색으로 대비시키는 staining이며, 특정 gene의 expression을 나타내는 표지가 아니다. paraffin이 staining된다는 선지는 슬라이드가 다루지 않는 내용이라, 정답 판단은 색과 구조의 대응(p.8)에만 근거한다.

**근거:** 10/22 슬라이드 p.8 · 전사본 없음.

**60. c**

**정답 선지:** fixation 과정의 cross-linking과 fragmentation이 분자 분석을 어렵게 할 수 있다.

p.7은 FFPE의 단점으로 cross-linking과 fragmentation이 분자 분석을 어렵게 할 수 있다는 점을, 장점으로 세포 세부 구조와 조직 구조가 잘 보존된다는 점을 든다. 따라서 "형태 보존이 나쁘다"는 설명은 반대다. paraffin embedding은 section을 지지하는 역할이며 nucleic acid를 복구하지 않는다.

**근거:** 10/22 슬라이드 p.6–7 · 전사본 없음.

**61. b**

**정답 선지:** bag — 슬라이드 / 열쇠 — patch / 출입 가능 여부 — 슬라이드 label

MIL에서 bag에는 label이 있지만, 그 안의 instance(열쇠)에는 개별 label이 없다. 어느 열쇠가 맞는지 모르는 상태에서 bag label만으로 학습하는 것이 핵심이다. 열쇠마다 label이 있다면 단일 instance 학습이 되고, label이 전혀 없다면 MIL의 supervision 신호가 사라진다.

**근거:** 10/22 슬라이드 p.26 · 전사본 없음.

## 검토 기록

### v2에서 바꾼 점

- **복합형 41–50번 추가:** 수업 중 퀴즈 10개가 모두 선지마다 다른 기술을 하나씩 넣고 하나를 비트는 형식이었다. 이를 반영해 단원별로 여러 개념을 한 문항에서 비교하도록 했다. 오답은 수업 퀴즈에서 쓰인 방식을 따랐다. 대소·방향 뒤집기(41, 49, 50), 맞는 문장에 틀린 꼬리 붙이기(43, 44, 45, 46), 비슷한 개념 바꿔치기(42, 47), 범위 축소(48)다.
- **다른 각도 반복 51–61번 추가:** v1에서 중복이라며 뺀 원래 7·13·16번의 개념(TDI, embedding 방향, 슬라이드 label과 patch)을 각각 41번 선지, 51번, 52번으로 되살렸다. 이번에는 정의를 반복하지 않고 다른 각도로 물었다. 그 밖에 MIL, aggregation, frozen transfer, 예측과 측정, PCC 같은 핵심 개념이 2~4회 서로 다른 방식으로 나오도록 했다.
- 1–40번은 v1 검토본을 그대로 유지했다.

### v1 검토 기록

첨부한 출제 유의사항을 기준으로 원본 40문항을 강의자료 p.1–54와 대조했다. 원본 파일은 바꾸지 않았다.

| 판정 | 문항 | 이유 |
|---|---|---|
| 교체 | 7 | 원래는 TDI 단독 문항으로 6번과 같은 내용이었고(보조 기능이 2문항), 근거 쪽수(p.8, 21)도 맞지 않았다. 빠져 있던 patch-level supervised learning의 annotation 부담 문항(p.22–24)으로 바꿨다. |
| 교체 | 13 | 원래 내용(patch embedding → 슬라이드 embedding)은 12·14번과 거의 같았다. 빠져 있던 WSI 규모와 patch 분할 문항(p.11, 21)으로 바꿨다. |
| 교체 | 16 | 원래 내용(환자 결과는 patch별 기여를 알려 주지 않음)은 11·18번과 같았다. 빠져 있던 "같은 image, 다른 임상 label" 문항(p.19–20)으로 바꿨다. |
| 선지 수정 | 8 | 오답 세 개가 "~를 대신했는가" 꼴의 터무니없는 진술이라 정답이 바로 보였다. p.12 기준으로 헷갈릴 만한 오답으로 바꿨다. |
| 선지 수정 | 31 | 오답 d(지표 단위)가 주제에서 벗어나 있었다. 과제 간 generalization라는 실제 오개념으로 바꿨다. |
| 해설 수정 | 15, 29, 31 | 15번은 근거 쪽을 p.8로 바로잡고 적용 문항임을 밝혔다. 29번은 출처 없는 "음성 쌍" 설명을 지웠다. 31번은 p.40의 panel별 차이를 보탰다. |
| 유지 | 나머지 32문항 | 정답 하나만 성립하고 근거 쪽이 맞는다. |

- 1–40번의 정답 분포는 a·b·c·d 각 10개이고, 교체 문항은 원래 정답 기호를 그대로 썼다. 41–61번은 a 5, b 6, c 6, d 4개다.
- 정답표와 해설의 정답이 같은지, 모든 문항에 선지가 4개씩 있는지 스크립트로 확인했다.
- 전사본이 없어 강의에서 실제로 무엇을 강조했는지는 확인하지 못했다. 모든 근거는 슬라이드 기준이다.
- 머리말에 적힌 "수업 중 퀴즈 정리본 10문항"은 받지 못한 자료라 확인하지 못했다.
- p.48–51(회사·인수·임상 성공률 수치)은 암기형이라 계속 제외했다. 40번(p.54)은 짧게 소개된 연구실 기술 소개 쪽이지만, AI 예측과 생물학적 검증을 연결하는 개념만 묻기 때문에 유지했다.
