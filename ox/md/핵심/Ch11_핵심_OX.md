# Ch11 핵심 OX 퀴즈

기존 OX 문제에서 이 단원의 주요 원리, 기술 간 비교, 결과 해석을 확인하는 14문항을 골랐습니다.

해설의 객관식 번호와 페이지·시간 표기는 원본 퀴즈의 근거입니다.

## 문제

**1.** Detector 앞의 grid는 산란된 X-ray를 줄이며, 이를 통해 환자에 들어가는 빔의 조사 범위를 좁힌다. ( O / X )

**2.** Indirect flat-panel detector는 phosphor와 photodiode를 거치고, direct flat-panel detector는 photoconductor에서 생긴 전하를 읽으며, 두 방식 모두 TFT array로 전기 신호를 읽는다. ( O / X )

**3.** 한 각도의 projection을 1D Fourier transform하면 2D frequency space에서 그 방향의 직선을 얻으므로, 그 각도가 빠지면 그 직선이 채울 정보가 빠진다. ( O / X )

**4.** MRI에서 gradient를 적용하지 않으면 신호를 받아도 주파수와 위상에 위치를 대응시키는 공간 인코딩 정보가 충분히 담기지 않는다. ( O / X )

**5.** 시각 자극 뒤 국소 혈류가 O₂ 소비 증가를 초과해 보상하면 deoxyhemoglobin이 줄고 MR dephasing이 약해져, T2*-weighted BOLD 신호가 커진다. ( O / X )

**6.** BOLD 신호의 크기로 그 영역에 있는 개별 neuron의 발화 횟수를 셀 수 있다. ( O / X )

**7.** PiB는 amyloid-β plaque에 결합하고 FDG의 uptake는 glucose metabolism을 반영하므로, 같은 뇌에서 두 신호가 서로 다른 방향으로 변할 수 있다. ( O / X )

**8.** PET detector ring에서 두 검출기가 거의 동시에 반응하면, 도착 시간 차이를 쓰지 않아도 두 검출기의 중점이 실제 사건의 위치라고 확정할 수 있다. ( O / X )

**9.** SPECT는 γ camera가 collimator로 방출 photon의 방향을 고르며, 장비 비용과 tracer 공급 면에서 접근성이 높은 편이다. ( O / X )

**10.** 일반 초음파와 elastography는 모두 경계의 echo 크기로 조직의 단단함을 직접 판단한다. ( O / X )

**11.** Photoacoustic imaging에서는 먼저 빛을 조직에 보낸 뒤, 조직에서 반사되어 되돌아온 빛을 probe로 받는다. ( O / X )

**12.** MR-guided FUS 연구에서 microbubbles와 함께 초음파를 쓴 목적은 표적의 BBB를 일시적으로 열어, 항amyloid 약물이 그 부위에 도달하기 쉽게 하는 것이다. ( O / X )

**13.** IFFT로 얻은 초기 영상을 모델에 넣는 방식은 image-domain reconstruction, 모델이 보완한 k-space를 IFFT하는 방식은 k-space reconstruction, 모델이 k-space를 받아 영상을 직접 출력하는 방식은 end-to-end reconstruction이다. ( O / X )

**14.** 원본과 복원 영상의 차이로 만든 abnormality map에서는 차이의 크기로 병변 유형까지 분류할 수 있다. ( O / X )

## 정답표

| 번호 | 정답 | 번호 | 정답 | 번호 | 정답 |
|---:|:---:|---:|:---:|---:|:---:|
| 1 | X | 6 | X | 11 | X |
| 2 | O | 7 | O | 12 | O |
| 3 | O | 8 | X | 13 | O |
| 4 | O | 9 | O | 14 | X |
| 5 | O | 10 | X |  |  |

## 해설

**1. X** 조사 범위를 제한하는 것은 **collimator**다. Grid는 조직에서 산란한 X-ray가 detector에 도달하는 것을 줄이며, filter는 저에너지 성분을 줄인다. [p.9–10 / 11/19 06:14–11:49] (객관식 2번)

**2. O** Phosphor가 X-ray를 빛으로, photodiode가 그 빛을 전하로 바꾸는 쪽이 indirect이고, photoconductor에서 X-ray를 바로 전하로 바꾸는 쪽이 direct다. [p.11 / 11/19 10:31–11:49] (객관식 3번)

**3. O** 그 한 줄은 여러 방향에서 모아 inverse transform할 자료이므로, 빠지면 단면 복원 자료가 줄어든다. [p.12–13 / 11/19 11:49–15:49] (객관식 5번)

**4. O** Gradient는 위치에 따라 자기장을 다르게 만들어 위치 정보를 주파수와 위상에 담는다. [p.17–19 / 11/19 17:58–21:54] (객관식 7번)

**5. O** 활성 부위의 혈류가 산소 소비를 초과해 보상하면 paramagnetic deoxyhemoglobin이 줄고, MR dephasing이 줄어 BOLD 신호가 커진다. [p.22–25 / 11/19 25:14–27:45] (객관식 9번)

**6. X** 개별 neuron의 발화 횟수나 다른 영역과의 기능적 연결, 분자 조성은 이 비교에서 직접 얻을 수 없다. T1 해부 구조가 과제 중에 변한 것도 아니다. [p.26, 28 / 11/19 27:45–30:05] (객관식 10번)

**7. O** 장비가 같아도 tracer 선택에 따라 생물학적 질문과 결과의 의미가 달라진다. [p.34–37 / 11/19 33:38–36:07] (객관식 12번)

**8. X** 기본 coincidence 검출로 얻는 것은 두 검출기를 이은 **선**이다. 도착 시간 차이를 활용하지 않으면 그 선 위의 한 점까지 정할 수 없고, 여러 사건의 선 정보를 모아 분포를 구한다. [p.35–37 / 11/19 36:07–38:55] (객관식 13번)

**9. O** SPECT는 체내에서 나온 개별 γ photon을 collimator로 방향을 제한해 읽고, 여러 각도의 정보로 단층을 재구성한다. 강의는 PET의 강점을 영상 성능으로, SPECT의 강점을 상대적으로 낮은 비용과 유연한 tracer 공급으로 비교했다. [p.36, 38–43 / 11/19 36:07–39:34] (객관식 14번)

**10. X** 일반 초음파는 acoustic impedance 차이로 생긴 echo를 쓰고, p.47의 elastography는 힘을 받았을 때 어느 조직이 더 **변형**되는지로 stiffness를 평가한다. [p.45–47 / 11/19 41:59–44:05, elastography p.47 도식] (객관식 15번)

**11. X** Photoacoustic imaging은 빛을 입력으로 쓰지만, 받는 것은 광흡수에 따른 조직의 열팽창이 만든 **압력파**이며 ultrasound probe로 읽는다. [p.45–47 / 11/19 41:59–44:05] (객관식 16번)

**12. O** p.50에서 MR-guided FUS와 microbubble은 표적 부위의 BBB를 일시적으로 열어 약물이 도달하기 쉽게 하는 데 쓰였다. [p.48–50 / 도식 기준, 관련 논의 11/19 44:05–47:08] (객관식 18번)

**13. O** p.53의 세 흐름 그대로다. End-to-end 방식은 undersampled k-space를 모델에 넣어 최종 영상을 직접 출력한다. [p.53 / 11/19 52:32–53:38] (객관식 20번)

**14. X** 큰 차이는 이상 후보를 찾는 단서이며, 그 크기만으로 병변의 존재나 종류를 확정할 수는 없다. 할 수 있는 일은 그 위치를 추가로 검토하는 것이다. [p.55–58 / 11/19 55:04–58:55] (객관식 22번)
