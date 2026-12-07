# 생체전기정보공학 모의고사

- `md/` : 문제은행 원본(문제·정답표·해설). 이 폴더의 파일을 바꾸면 GitHub Actions가 `index.html`을 자동으로 다시 만든다.
- `template.html` : 모의고사 화면. `build.py`가 `md/`의 내용을 넣어 `index.html`을 만든다.
- 문제 수 10·20·30·40·50·60 선택, 매 회 In silico Protein Design 3문항(1·2 / 3·4 / 5·6번에서 하나씩) 고정 출제.
- GitHub Pages로 열고 iPhone Safari에서 "홈 화면에 추가"하면 앱처럼 쓰고, 한 번 연 뒤에는 오프라인에서도 열린다.

## OX 퀴즈 (`ox/`)

- 주소: https://yunseongwook02.github.io/bioelectric-mock-exam/ox/
- `ox/md/` : 전체 OX 문제은행, `ox/md/핵심/` : 핵심 OX 문제은행. 바꾸면 GitHub Actions가 `ox/index.html`을 다시 만든다.
- `ox/build.py`는 문제·해설·정답표가 서로 맞지 않으면 멈춘다.
- 핵심/전체 범위, 단원, 문제 수(10·20·30·전부), 순서 섞기 선택. 틀린 문제는 오답노트에 쌓이고 ★ 표시도 할 수 있다(브라우저에 저장).
