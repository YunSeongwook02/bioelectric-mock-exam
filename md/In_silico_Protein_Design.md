# In silico Drug (Protein) Design 시험 대비 퀴즈 (6문제)

> 문제를 먼저 풀고, 정답과 해설은 맨 아래에서 확인하세요.

---

## 문항별 근거 자료

<details>
<summary>문항별 자료와 전사 위치 펼치기</summary>

쪽수는 특강 PDF 기준이다. TODO 문항의 개념 보충 출처는 해설에 표시했다.

| 문항 | 자료 | 전사 | 검토한 핵심 |
|---|---|---|---|
| 1 | 13·14쪽 | 04:55–05:35 | 골격·서열·예측 구조의 흐름 |
| 2 | 14쪽 | 04:55–05:35 | 실습 도구의 역할 |
| 3 | 13·14쪽 | 05:35 | 재예측과 목표 골격 비교 |
| 4 | 24쪽 TODO 1 | 03:07 (MSA 일반 설명) | 항체 가변 부위와 MSA |
| 5 | 24쪽 TODO 2 | 05:35 (신뢰도 출력 설명) | 신뢰도 지표의 평가 범위 |
| 6 | 24쪽 TODO 2 | — | 지표 차이의 적용 |

</details>

## 문제

**1.** 목표로 하는 3차원 backbone이 이미 정해져 있다. 첫 번째 계산에서 후보를 얻고, 두 번째 계산에서 그 후보가 목표와 비슷한 구조를 형성할지 점검하려 한다. 두 계산의 입출력 순서로 가장 적절한 것은?

- a) 목표 backbone → 후보 backbone, 후보 backbone → 후보 서열
- b) 목표 backbone → 후보 서열, 후보 서열 → 예측 backbone
- c) 목표 backbone → 후보 서열, 목표 backbone → 두 번째 후보 서열
- d) 후보 서열 → 예측 backbone, 예측 backbone → 두 번째 후보 서열
- e) 후보 서열 → 예측 backbone, 후보 서열 → 두 번째 예측 backbone

**2.** 계산 과정을 세 작업으로 나누었다. (가)는 아직 정해지지 않은 단백질 골격을 생성하고, (나)는 그 골격에 맞는 아미노산을 선택하며, (다)는 완성된 서열에서 3차원 구조를 예측한다. 각 작업에 적합한 도구의 조합은?

- a) (가) ProteinMPNN / (나) RFDiffusion / (다) AlphaFold 3
- b) (가) RFDiffusion / (나) AlphaFold 3 / (다) ProteinMPNN
- c) (가) AlphaFold 3 / (나) ProteinMPNN / (다) RFDiffusion
- d) (가) RFDiffusion / (나) ProteinMPNN / (다) AlphaFold 3
- e) (가) AlphaFold 3 / (나) RFDiffusion / (다) ProteinMPNN

**3.** 두 후보 서열의 구조를 각각 예측했다. 예측 모델의 평균 pLDDT는 서로 비슷하다. 어느 후보가 처음에 설계한 backbone을 더 잘 재현했는지 비교하기에 가장 적절한 방법은?

- a) 각 예측 구조를 목표 backbone과 정렬하고, 대응하는 골격 원자들의 RMSD를 비교한다.
- b) 각 예측 모델의 pTM을 비교하고, pTM이 높은 쪽의 골격이 목표에 더 가깝다고 판단한다.
- c) 두 예측 구조를 서로 정렬하고, 두 구조 사이의 RMSD로 어느 쪽이 목표에 가까운지 판단한다.
- d) 두 후보의 평균 pLDDT가 비슷하므로 목표 골격을 비슷한 정도로 재현했다고 판단한다.
- e) 두 후보 서열에서 같은 아미노산의 비율을 구해 목표 골격의 재현 정도를 비교한다.

**4.** 여러 항체 서열을 정렬했더니 보존된 구간은 잘 맞았지만, 가변 구간에서는 서열과 길이 차이 때문에 어느 잔기끼리 대응하는지 불분명했다. 이때 MSA가 가변 구간의 구조 예측에 주는 정보는 어떻게 해석하는 것이 가장 적절한가?

- a) 보존 구간이 잘 맞으므로 가변 구간의 각 열도 같은 신뢰도로 해석할 수 있다.
- b) 가변 구간에 서로 다른 잔기가 많을수록 어떤 두 위치가 함께 변했는지 더 확실히 알 수 있다.
- c) 가변 구간의 대응 관계가 불확실하면 어느 위치들이 함께 변하는지 파악하기 어려워 구조 단서가 약해질 수 있다.
- d) 가변 구간의 길이 차이를 gap으로 표시하면 각 열이 대응 위치라는 점이 확인된다.
- e) 가변 구간의 전체 서열 유사도를 구하면 위치별 변이 패턴의 신뢰도를 판단할 수 있다.

**5.** AlphaFold 3 결과에서 (가) 특정 원자 주변의 국소 구조, (나) 단백질 복합체에서 성분들의 상대적 배치, (다) 모델의 전체 3차원 구조에 대한 예측 신뢰도를 확인하려 한다. 각각에 해당하는 지표는?

- a) (가) pTM / (나) ipTM / (다) pLDDT
- b) (가) pLDDT / (나) pTM / (다) ipTM
- c) (가) ipTM / (나) pLDDT / (다) pTM
- d) (가) pTM / (나) pLDDT / (다) ipTM
- e) (가) pLDDT / (나) ipTM / (다) pTM

**6.** 두 단백질 복합체의 예측 모델 X와 Y를 비교했다. 두 모델에서 각 단백질의 위치별 pLDDT는 비슷한 수준이지만, ipTM은 X가 Y보다 높다. 이 결과가 직접 뒷받침하는 해석은?

- a) X에서 각 단백질의 국소 구조가 더 신뢰할 만하다.
- b) X에서 두 단백질의 상대적 위치와 방향에 대한 예측 신뢰도가 더 높다.
- c) X에서 두 단백질의 실제 결합 친화도가 더 높다.
- d) X의 전체 구조에 대한 pTM도 Y보다 반드시 높다.
- e) X와 Y의 pLDDT가 비슷하므로 두 모델의 계면 예측 신뢰도도 비슷하다.

---

## 정답 한눈에 보기

| 1 | 2 | 3 | 4 | 5 | 6 |
|---|---|---|---|---|---|
| b | d | a | c | e | b |

## 해설

**1. (b)** 목표 backbone에 맞는 amino acid sequence를 먼저 생성한다. 이어 그 서열에서 구조를 예측해야 목표 backbone과 비교할 수 있다. [강의자료 근거: p.13, 14]

**2. (d)** RFDiffusion은 Backbone Design, ProteinMPNN은 Sequence Generation, AlphaFold 3는 Reprediction을 담당한다. [강의자료 근거: p.14; 관련 전사 04:55–05:35]

**3. (a)** RMSD는 정렬한 두 구조의 대응 원자 위치가 얼마나 다른지 나타낸다. 여기서는 두 후보를 각각 목표 backbone과 비교한다. pLDDT는 예측 구조의 국소 신뢰도다. [강의자료 근거: p.13; pLDDT 정의 보충: EMBL-EBI](https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/how-to-assess-the-quality-of-alphafold-3-predictions/)

**4. (c)** 공변이 패턴을 해석하려면 여러 서열에서 같은 위치에 대응하는 잔기들을 비교할 수 있어야 한다. 문항의 가변 구간에서는 그 대응 자체가 불확실하다. [p.24 TODO 1의 MSA 힌트 보충 근거](https://pmc.ncbi.nlm.nih.gov/articles/PMC7355305/)

**5. (e)** pLDDT는 국소 구조, ipTM은 복합체 성분 사이의 상대적 배치, pTM은 전체 구조의 예측 신뢰도를 나타낸다. [p.24 TODO 2 정의 보충: EMBL-EBI](https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/how-to-assess-the-quality-of-alphafold-3-predictions/)

**6. (b)** ipTM 차이는 예측한 성분 간 상대적 배치의 신뢰도 차이를 나타낸다. 실제 결합 친화도를 알려면 별도의 실험 근거가 필요하다. [p.24 TODO 2 적용 근거: EMBL-EBI](https://www.ebi.ac.uk/training/online/courses/alphafold/alphafold-3-and-alphafold-server/how-to-assess-the-quality-of-alphafold-3-predictions/)
