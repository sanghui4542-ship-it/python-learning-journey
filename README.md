# Python 학습 1일차 | 첫 프로그램 실행과 Git 한글 깨짐 해결

**2026.12.23** · Windows PowerShell · VS Code · Python 3.14.11 · pip 26.3

VS Code에서 파이썬으로 자기소개 세 줄을 출력하고 GitHub에 첫 실습 코드를 올렸다. 첫 커밋의 한글 제목이 깨져 보여, 터미널의 문자 설정을 바꾼 뒤 같은 커밋을 다시 조회해 저장된 제목을 확인했다.

## 1. 개발 환경 설정

- `python --version`과 `py --version`으로 두 명령 모두 Python 3.14.11을 실행하는지 확인했다.
- `python -m pip --version`으로 Python 3.14에 연결된 pip 26.3을 확인했다.
- VS Code에서 Microsoft의 Python 확장을 설치하고 `Python 3.14 (64-bit)`를 실행기로 선택했다.

처음에는 명령 팔레트에서 `Python: Select Interpreter`를 검색해도 `No matching commands`가 표시됐다. 당시 폴더가 제한 모드(`Restricted Mode`)로 열려 있었다. 이후 `hello.py`를 연 상태에서 실행기 목록이 표시됐고, 선택한 파이썬으로 파일을 실행했다.

## 2. 첫 출력 실습

[hello.py](./hello.py)에 `print()`를 세 번 작성했다. 터미널에 영어 인사, 한글 자기소개, 학습 시작 문장이 작성한 순서대로 한 줄씩 출력됐다.

| Java에서 쓰던 코드 | Python으로 작성한 코드 |
| --- | --- |
| `System.out.println("Hello Python!");` | `print("Hello Python!")` |

두 코드 모두 문장을 출력한 뒤 줄을 바꾼다. Python에서는 파일에 출력문을 바로 작성해 실행할 수 있었다.

### 문자열과 정수에서 달라지는 `+`의 역할

[number.py](./number.py)에서 따옴표의 위치를 바꿔 가며 세 줄의 출력 결과를 비교했다.

| 작성한 코드 | 실행 결과 | 결과가 나온 이유 |
| --- | --- | --- |
| `print("10 + 20")` | `10 + 20` | 식 전체가 문자열이라 공백과 `+`까지 그대로 출력됐다. |
| `print(10 + 20)` | `30` | 두 정수를 더했다. |
| `print("10" + "20")` | `1020` | 두 문자열을 순서대로 이어 붙였다. |

첫 번째 줄에서는 `+`도 문자열의 일부였다. 두 번째와 세 번째 줄에서는 `+` 양쪽의 자료형에 따라 덧셈과 문자열 연결로 동작이 달라졌다.

## 3. GitHub 연결과 커밋 기록

GitHub에서 README를 먼저 생성했기 때문에 로컬 폴더에 원격 주소를 등록한 뒤 `git pull origin main`으로 기존 기록을 가져왔다. 첫 전송에는 `git push -u origin main`을 사용해 로컬 `main`이 `origin/main`을 추적하도록 설정했다.

| 커밋 | 작업 내용 |
| --- | --- |
| [0142974](https://github.com/sanghui4542-ship-it/python-learning-journey/commit/0142974) | [hello.py](./hello.py)와 [number.py](./number.py)를 포함한 첫 실습 코드 등록 |
| [5ae6ae8](https://github.com/sanghui4542-ship-it/python-learning-journey/commit/5ae6ae8) | [.gitignore](./.gitignore) 추가 및 개인 설정 파일 추적 해제 |
| [95662fe](https://github.com/sanghui4542-ship-it/python-learning-journey/commit/95662fe) | 커밋 규칙과 코드 검증·디버깅 일지 등록 |

첫 커밋에는 개인 편집기 설정인 `.vscode/settings.json`도 포함됐다. 이미 추적 중인 파일에는 `.gitignore`만 추가해도 제외 규칙이 바로 적용되지 않는다. `.vscode/`를 제외 목록에 넣고 `git rm -r --cached .vscode`로 로컬 파일을 유지한 채 Git의 추적을 해제했다.

## 4. Git 한글 깨짐과 표준 출력 오류

### 증상

첫 커밋 제목의 한글이 깨져 보였다. `git init`과 첫 `git commit` 직후에는 다음 오류도 표시됐다.

```text
fatal: unknown write failure on standard output
```

### 확인 과정

첫 번째 push 결과에 `eed39df..0142974  main -> main`이 표시됐다. 커밋이 원격 저장소에 반영된 것을 확인한 뒤, PowerShell의 출력 설정을 UTF-8로 바꾸고 기존 커밋을 다시 조회했다.

```powershell
chcp 65001
[Console]::OutputEncoding = [System.Text.Encoding]::UTF8
git log -1 --oneline
```

```text
0142974 (HEAD -> main, origin/main) study: Python 개발 환경 구축 및 기본 출력 함수 실습
```

같은 커밋 번호에서 원래 작성한 한글 제목을 읽을 수 있었다. 커밋 메시지를 수정하거나 다시 올릴 필요가 없었다.

### PowerShell 시작 설정

매번 명령을 입력하는 수고를 줄이기 위해 개인 프로필 파일을 만들고 `notepad $PROFILE`로 열어 다음 설정을 저장했다.

```powershell
chcp 65001 | Out-Null
[Console]::InputEncoding = [System.Text.UTF8Encoding]::new($false)
[Console]::OutputEncoding = [System.Text.UTF8Encoding]::new($false)
$OutputEncoding = [System.Text.UTF8Encoding]::new($false)
```

### 기존 터미널에서 확인한 결과

| 확인 명령 | 관찰한 결과 |
| --- | --- |
| `chcp` | `Active code page: 65001` |
| `[Console]::OutputEncoding.WebName` | `utf-8` |
| `git log -2 --oneline` | `95662fe`와 `5ae6ae8`의 한글 제목이 정상적으로 표시됨 |

한글 출력이 정상으로 돌아왔고 이후 커밋에서는 표준 출력 오류가 다시 나타나지 않았다. 다만 표준 출력 오류의 원인이 한글 깨짐과 같았는지는 확인되지 않았다.

### PowerShell 실행 정책과 프로필 로드 오류

새 Windows PowerShell을 열자 스크립트 실행이 차단돼 프로필을 불러올 수 없다는 오류가 표시됐다. 한글 커밋 제목은 읽을 수 있었지만 코드 페이지가 `949`였고, 외부 프로그램에 텍스트를 보낼 때 쓰는 `$OutputEncoding`은 `us-ascii`였다.

`Get-ExecutionPolicy -List`로 확인하니 모든 범위가 `Undefined`였다. `Get-ExecutionPolicy`로 실제 적용 중인 정책을 확인하니 프로필 실행을 막는 `Restricted`였다. 직접 작성한 프로필이 실행되도록 현재 사용자 범위에서만 정책을 변경했다.

```powershell
Set-ExecutionPolicy -Scope CurrentUser -ExecutionPolicy RemoteSigned
```

### 새 터미널에서 UTF-8 재검증

Windows PowerShell을 새로 열고 인코딩 설정 명령을 다시 입력하지 않은 상태에서 다음 항목을 확인했다.

| 확인 명령 | 관찰한 결과 |
| --- | --- |
| `Get-ExecutionPolicy -Scope CurrentUser` | `RemoteSigned` |
| `chcp` | `Active code page: 65001` |
| `[Console]::InputEncoding.WebName` | `utf-8` |
| `[Console]::OutputEncoding.WebName` | `utf-8` |
| `$OutputEncoding.WebName` | `utf-8` |
| `git log -2 --oneline` | `7025710`과 `0fd8a1f`의 한글 제목이 정상적으로 표시됨 |

프로필 로드 오류가 사라졌고, 콘솔 입력과 출력뿐 아니라 외부 프로그램에 텍스트를 보낼 때도 UTF-8이 자동으로 적용됐다.

## 5. 오늘 배운 점

오류가 표시됐을 때는 저장된 기록과 화면에 표시된 내용을 따로 확인해야 한다. 이번에는 **커밋 번호가 같은지 대조한 덕분에** 이미 저장한 기록을 바꾸지 않고 한글 제목을 확인할 수 있었다.

---

# Python 학습 2일차 | 변수와 자료형 변환

**2026.12.24** · [코드 검증일지 V13~V17](./docs/Python_코드검증_디버깅일지.xlsx)

## 1. 출력이 같아도 자료형은 다르다

[number.py](./number.py)에서 `print(2000)`과 `print("2000")`을 실행하니 둘 다 화면에 `2000`으로 보였다. [birth_year.py](./birth_year.py)에서는 값과 함께 `type()`을 출력해 변환 전후를 비교했다.

```python
current_year = 2026
birth_year_text = "2000"
birth_year = int(birth_year_text)
```

`birth_year_text`에는 문자열 `"2000"`이 그대로 남았고, `birth_year`에는 정수 `2000`이 저장됐다.

## 2. 두 가지 방법으로 연도 차이 계산하기

```python
year_gap = current_year - birth_year
year_gap2 = current_year - int(birth_year_text)
```

첫 번째 식은 미리 변환한 정수를 사용하고, 두 번째 식은 뺄셈할 때 문자열을 정수로 변환한다. 기준 연도는 2026년으로 고정하고 출생 연도만 바꿔 결과를 비교했다.

| 출생 연도 문자열 | 예상 차이 | `year_gap` | `year_gap2` |
| --- | ---: | ---: | ---: |
| `"2000"` | 26년 | 26년 | 26년 |
| `"1998"` | 28년 | 28년 | 28년 |
| `"2026"` | 0년 | 0년 | 0년 |

세 경우 모두 두 식의 결과가 예상과 일치했다. 이미 정수로 변환한 값을 `birth_year`에 저장해 두면 계산할 때 `int()`를 다시 호출할 필요가 없다.
