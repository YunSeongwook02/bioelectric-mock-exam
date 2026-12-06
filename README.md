# 생체전기정보공학 모의고사

- `md/` : 문제은행 원본(문제·정답표·해설). 이 폴더의 파일을 바꾸면 GitHub Actions가 `index.html`을 자동으로 다시 만든다.
- `template.html` : 모의고사 화면. `build.py`가 `md/`의 내용을 넣어 `index.html`을 만든다.
- 문제 수 10·20·30·40·50·60 선택, 매 회 In silico Protein Design 3문항(1·2 / 3·4 / 5·6번에서 하나씩) 고정 출제.
- GitHub Pages로 열고 iPhone Safari에서 "홈 화면에 추가"하면 앱처럼 쓰고, 한 번 연 뒤에는 오프라인에서도 열린다.
