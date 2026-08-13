# 나만의 프롬프트 관리 (My Prompt Manager)

이전 미션에서 만든 AI 프롬프트를 한곳에 모아 두고 **추가 · 조회 · 검색 · 즐겨찾기**로
관리하는 Python 콘솔 프로그램입니다.
외부 라이브러리 없이 파이썬 표준 문법(리스트, 딕셔너리, 조건문, 반복문, 함수)만으로 만들었습니다.

**저장소:** https://github.com/PSHUN03/Codyssey-A1-1

## 실행 방법

**필요 환경:** Python 3.10 이상

```bash
git clone https://github.com/PSHUN03/Codyssey-A1-1.git
cd Codyssey-A1-1
python prompt_manager.py
```

Windows에서 `python` 명령이 동작하지 않으면 `py prompt_manager.py` 로 실행합니다.
실행하면 메뉴가 나타나고, 번호를 입력해 기능을 선택합니다. `0`을 누르면 종료됩니다.

```
=== 나만의 프롬프트 관리 ===
 1. 프롬프트 추가
 2. 프롬프트 목록
 3. 카테고리별 조회
 4. 프롬프트 검색
 5. 프롬프트 상세 보기
 6. 즐겨찾기 관리
 7. 즐겨찾기 목록
 8. 프롬프트 수정
 9. 프롬프트 삭제
10. 조회수 Top 목록
11. JSON 파일로 저장
12. JSON 파일에서 불러오기
13. Markdown으로 내보내기
 0. 종료
선택:
```

## 기능 목록

| 번호 | 기능 | 설명 |
|:---:|---|---|
| 1 | 프롬프트 추가 | 제목·내용·카테고리를 입력받아 등록합니다. 빈 값은 다시 입력을 요청하고, 즐겨찾기 기본값은 `False`입니다. |
| 2 | 프롬프트 목록 | 등록된 모든 프롬프트를 번호·카테고리·제목·즐겨찾기(⭐)와 함께 출력합니다. |
| 3 | 카테고리별 조회 | 카테고리를 선택하면 해당 카테고리의 프롬프트만 보여 줍니다. |
| 4 | 프롬프트 검색 | 키워드가 제목 또는 내용에 포함된 프롬프트를 찾습니다. (대소문자 구분 없음) |
| 5 | 프롬프트 상세 보기 | 번호를 입력하면 제목·카테고리·즐겨찾기·조회수·내용 전체를 보여 줍니다. |
| 6 | 즐겨찾기 관리 | 번호를 입력해 즐겨찾기를 추가하거나 해제합니다. |
| 7 | 즐겨찾기 목록 | 즐겨찾기한 프롬프트만 모아서 봅니다. |
| 8 | 프롬프트 수정 | 제목·내용·카테고리를 수정합니다. (엔터만 누르면 기존 값 유지) |
| 9 | 프롬프트 삭제 | 확인 후 프롬프트를 삭제합니다. |
| 10 | 조회수 Top 목록 | 상세 보기 횟수가 많은 순서로 상위 5개를 보여 줍니다. |
| 11 | JSON 파일로 저장 | 현재 프롬프트 전체를 `prompts.json` 으로 저장합니다. |
| 12 | JSON 파일에서 불러오기 | `prompts.json` 을 읽어 목록을 복원합니다. |
| 13 | Markdown으로 내보내기 | 카테고리별로 `exports/카테고리.md` 파일을 만듭니다. |
| 0 | 종료 | 프로그램을 종료합니다. |

1\~7번은 필수 기능, 8\~13번은 보너스 과제 기능입니다.
잘못된 번호를 입력하면 안내 메시지를 출력하고 다시 메뉴로 돌아옵니다.

> 프롬프트와 즐겨찾기 상태는 **프로그램이 실행되는 동안에만** 유지되고 종료하면 초기화됩니다.
> 계속 보관하려면 11번으로 저장하고, 다음 실행에서 12번으로 불러오세요.

## 등록된 프롬프트 카테고리

카테고리는 아래 6가지가 미리 정의되어 있고, 추가할 때 목록에 없는 이름을 직접 입력할 수도 있습니다.

| 카테고리 | 설명 | 기본 등록 프롬프트 |
|---|---|---|
| 텍스트 생성 | 글·문서·카피 등 텍스트를 만드는 프롬프트 | 블로그 글 작성 도우미 ⭐ |
| 이미지 생성 | 이미지 생성 AI에 넣을 화풍·구도 지시문 | 제품 썸네일 이미지 생성 |
| 영상 생성 | 영상 기획·스크립트·장면 구성 프롬프트 | 숏폼 광고 스크립트 작성 |
| 페르소나 | AI에게 역할과 말투를 부여하는 프롬프트 | IT 컨설턴트 페르소나 ⭐ |
| 자동화 | 반복 업무를 자동으로 처리하는 프롬프트 | 뉴스레터 요약 자동화 |
| 기타 | 위 분류에 속하지 않는 프롬프트 | - |

## 데이터 구조

프롬프트는 **딕셔너리**로 만들고, 이 딕셔너리들을 **리스트**에 담아 관리합니다.

```python
prompts = [
    {
        "title": "블로그 글 작성 도우미",   # 제목
        "content": "당신은 10년 경력의...",  # 내용
        "category": "텍스트 생성",          # 카테고리
        "favorite": True,                   # 즐겨찾기 여부
        "views": 0,                         # 조회수 (보너스)
    },
]
```

기능은 모두 별도의 함수로 나누어 두었습니다.
(`show_menu()`, `add_prompt()`, `show_list()`, `show_by_category()`, `search_prompt()`,
`show_detail()`, `toggle_favorite()`, `show_favorites()` 등)

## 개발 환경

| VSCode 확장 | Python / Git 버전 |
|---|---|
| ![VSCode 확장](docs/screenshots/01_vscode_extensions.png) | ![Python·Git 버전](docs/screenshots/02_python_git_version.png) |

| Git 사용자 설정 | hello.py 실행 |
|---|---|
| ![Git 설정](docs/screenshots/03_git_config.png) | ![hello.py 실행](docs/screenshots/04_hello_py_run.png) |

**VSCode–GitHub 계정 연동**

![VSCode GitHub 로그인](docs/screenshots/05_vscode_github_login.png)

## 실행 화면

**메뉴 화면**

![메뉴](docs/screenshots/06_menu.png)

**프롬프트 추가**

![프롬프트 추가](docs/screenshots/07_add_prompt.png)

**프롬프트 목록**

![프롬프트 목록](docs/screenshots/08_prompt_list.png)

**카테고리별 조회**

![카테고리별 조회](docs/screenshots/09_category_view.png)

**프롬프트 검색**

![프롬프트 검색](docs/screenshots/10_search_found.png)

**프롬프트 상세 보기**

![상세 보기](docs/screenshots/12_detail_view.png)

**즐겨찾기 관리 / 즐겨찾기 목록**

| 즐겨찾기 추가 | 즐겨찾기 목록 |
|---|---|
| ![즐겨찾기 추가](docs/screenshots/13_favorite_add.png) | ![즐겨찾기 목록](docs/screenshots/14_favorite_list.png) |

**잘못된 번호 입력 / 종료**

| 잘못된 번호 (`99`) | 종료 (`0`) |
|---|---|
| ![잘못된 번호](docs/screenshots/15_invalid_input.png) | ![종료](docs/screenshots/16_exit.png) |

보너스 기능(수정·삭제·조회수 Top·JSON 저장/불러오기·Markdown 내보내기)의 실행 화면은
[`docs/screenshots/`](docs/screenshots) 폴더에 함께 담아 두었습니다.

## Git 저장소 기록

### 커밋

기능 단위로 나누어 **20개가 넘는** 커밋을 남겼습니다. (아래는 작성 시점의 기록)

```
* 4296f90 docs: 스크린샷을 docs/screenshots로 정리하고 안내 문서 제거
* bf6c478 docs: 제출 체크리스트와 스크린샷 가이드 추가
* 5246b04 docs: README에 실행 방법·기능 목록·카테고리 설명 보강
* 55e6b85 feat: 카테고리별 Markdown 내보내기 기능 구현 (보너스)
* b7efe07 feat: JSON 파일 저장·불러오기 기능 구현 (보너스)
* 7126632 feat: 조회수 기준 Top 목록 기능 구현 (보너스)
* e7aedcb feat: 프롬프트 삭제 기능 구현 (보너스)
* 64a6a8c feat: 프롬프트 수정 기능 구현 (보너스)
* 76f15be feat: 즐겨찾기 추가·해제와 즐겨찾기 목록 구현
* 88b5297 feat: 프롬프트 상세 보기 구현 및 조회수 기록
* a9d4c0f feat: 키워드 검색 기능 구현
* b7d9648 feat: 카테고리별 조회 기능 구현
*   cefee21 Merge branch 'feature/prompt-list'
|\
| * 2880b96 feat: 프롬프트 목록 출력 기능 구현
|/
* 83fa6de feat: 프롬프트 추가 기능 구현
* d3de410 feat: 메뉴 출력과 번호 선택 반복문 구현
* 49426a2 feat: 기본 프롬프트 데이터와 공통 함수 추가
* e076c4b chore: 개발 환경 확인용 hello.py 추가
* 6db8614 docs: README에 프로젝트 제목과 한 줄 소개 작성
* fc8bc86 chore: 저장소 초기화 및 .gitignore 추가
```

### 브랜치 생성과 병합

**프롬프트 목록** 기능은 `main`이 아닌 별도 브랜치에서 작업한 뒤 병합했습니다.

```bash
git checkout -b feature/prompt-list   # 브랜치 생성 및 이동
# ... 목록 기능 구현 후 커밋 (2880b96)
git checkout main
git merge --no-ff feature/prompt-list # 병합 커밋 cefee21
```

`--no-ff` 로 병합해 위 그래프에 분기(`|\`)와 병합(`|/`) 선이 그대로 남아 있습니다.

| `git log --oneline --graph --all` | `git branch -a` |
|---|---|
| ![git log 그래프](docs/screenshots/25_git_log_graph.png) | ![git branch -a](docs/screenshots/26_git_branch_all.png) |

`push` · `pull` · `clone` 실행 결과와 GitHub 저장소 · 커밋 목록 페이지 화면은
[`docs/screenshots/`](docs/screenshots) 폴더의 27~31번 파일에 있습니다.

## 파일 구성

| 파일 | 설명 |
|---|---|
| `prompt_manager.py` | 프로그램 본체. 기능별로 함수가 분리되어 있습니다. |
| `hello.py` | 개발 환경 확인용 `print("Hello")` 파일 |
| `docs/screenshots/` | 개발 환경 설정 · 실행 결과 · Git 기록 스크린샷 |
| `prompts.json` | 11번 실행 시 생성 (자동 생성물이라 Git 추적 제외) |
| `exports/` | 13번 실행 시 생성 (자동 생성물이라 Git 추적 제외) |
이 저장소는 Codyssey A1-1 미션 결과물입니다.
