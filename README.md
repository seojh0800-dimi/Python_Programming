<div align="center">

<h1 align="center"><img src="https://cdn.simpleicons.org/python/FFFFFF" alt="Python 로고" width="40" height="40" style="vertical-align: middle;"> Python Programming</h1>

### 문법부터 데이터베이스 · 웹 앱 · AI까지, 직접 만들며 배우는 파이썬

폴더별 실습 코드를 실행하고 수정하면서 Python 프로그래밍의 기초와 응용을 익혀요.

<br>

![Python](https://img.shields.io/badge/Python-Practice-3776AB?style=for-the-badge&logo=python&logoColor=white)
![SQLite](https://img.shields.io/badge/SQLite-Database-003B57?style=for-the-badge&logo=sqlite&logoColor=white)
![Streamlit](https://img.shields.io/badge/Streamlit-Web_App-FF4B4B?style=for-the-badge&logo=streamlit&logoColor=white)
![AI](https://img.shields.io/badge/AI-Projects-7C3AED?style=for-the-badge)

<br>

**기초를 탄탄하게 · 예제로 익히고 · 프로젝트로 완성하기**

</div>

---

## 🧭 학습 로드맵

기초 문법부터 실제 데이터를 다루는 프로젝트까지, 단계별로 실습을 이어갑니다.

| 단계 | 폴더 | 학습 주제 |
|:---:|:---|:---|
| 01 | `00_io` | 입력과 출력 |
| 02 | `01_datatype` | 자료형과 변수 |
| 03 | `02_operator` | 연산자 |
| 04 | `03_control` | 조건문과 반복문 |
| 05 | `04_collection` | 리스트, 튜플, 딕셔너리 등 컬렉션 |
| 06 | `05_function` | 함수 |
| 07 | `06_module` | 모듈과 패키지 |
| 08 | `07_class` | 클래스와 객체 지향 프로그래밍 |
| 09 | `08_exception` | 예외 처리 |
| 10 | `09_file` | 파일 읽기와 쓰기 |
| 11 | `10_db` | SQLite 데이터베이스 |
| 12 | `11_openapi` | Open API 호출 예제 |
| 13 | `12_web` | 웹 관련 파이썬 예제 |
| 14 | `13_openapi_project` | 급식 Open API · SQLite · Streamlit 조회 앱 |
| 15 | `14_ai` | Hugging Face 텍스트·이미지 분류 모델 실습 |

---

## 🚀 시작하기

### 1. 예제 실행

저장소를 내려받고 Python 환경을 준비한 다음, 저장소 루트에서 원하는 스크립트를 실행하세요.

```powershell
python .\01_datatype\ex1.py
```

> **참고**<br>
> 예제마다 필요한 라이브러리가 다릅니다. 스크립트의 `import` 문과 주석에 적힌 설치 안내를 확인한 뒤 설치하세요. 데이터베이스 예제는 실행 과정에서 SQLite 파일을 사용하거나 생성할 수 있습니다.

### 2. 급식 조회 앱

`13_openapi_project`는 날짜별 급식 정보를 조회하는 Streamlit 앱입니다. SQLite에 저장된 정보가 있으면 먼저 사용하고, 없으면 나이스 급식 Open API에서 조회한 뒤 데이터베이스에 저장합니다.

```powershell
cd .\13_openapi_project
streamlit run app.py
```

앱 실행에 필요한 `streamlit`, `pandas`, `requests`, `python-dotenv` 등을 Python 환경에 설치하세요. API 조회를 사용하려면 이 폴더에서 사용하는 환경 변수와 API 키를 준비해야 합니다.

---

## 🤖 AI 실습실

`14_ai`에서는 Hugging Face 모델을 활용해 텍스트와 이미지를 다루는 방법을 익힙니다.

| 실습 파일 | 내용 |
|:---|:---|
| `ex1.py` | 사전 학습 텍스트 파이프라인: 분류, 빈칸 채우기, 텍스트 생성 |
| `ex2.py`–`ex3.py` | 텍스트 분류 모델 파인 튜닝과 저장한 모델 사용 |
| `ex4.py`–`ex5.py` | 텍스트 생성 모델 파인 튜닝과 저장한 모델 사용 |
| `ex6.py` | 사전 학습 이미지 분류 파이프라인 |
| `ex7.py`–`ex8.py` | 이미지 분류 모델 파인 튜닝과 저장한 모델 사용 |

### 🧰 필요한 라이브러리와 데이터

AI 실습에는 `transformers`, `torch`가 사용되며, 이미지 예제에는 `pillow`와 `torchvision`도 필요할 수 있습니다. 모델을 처음 불러올 때 다운로드가 발생할 수 있고, 파인 튜닝에는 추가 시간과 메모리·연산 자원이 필요합니다.

`data`, `dataset`, `images` 폴더에는 실습용 데이터와 이미지가 들어 있습니다. 학습을 먼저 실행해야 사용할 수 있는 예제는 해당 모델 파일이 생성된 뒤 실행하세요.

### 🧪 텍스트 생성 모델 파인 튜닝

[`14_ai/ex4.py`](14_ai/ex4.py)는 `Qwen/Qwen3-1.7B-Base`를 불러와 LoRA 어댑터를 학습합니다. Windows에서 NVIDIA GPU를 사용하려면 CUDA 지원 PyTorch와 `transformers`, `peft`를 설치하세요. 아래 명령은 RTX 4060에서 확인한 CUDA 12.8용 PyTorch 설치 예시입니다. VS Code에서 선택한 Python 환경의 터미널에서 실행해야 합니다.

```powershell
python -m pip install --upgrade --force-reinstall "torch==2.11.0+cu128" --index-url https://download.pytorch.org/whl/cu128
python -m pip install --upgrade "transformers>=4.51.0" peft
```

CUDA가 인식되는지 확인한 다음 저장소 루트에서 학습 스크립트를 실행합니다.

```powershell
python -c "import torch; print(torch.__version__); print(torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'CUDA unavailable')"
python .\14_ai\ex4.py
```

첫 실행 시 모델 다운로드가 필요합니다. 학습된 LoRA 어댑터는 `14_ai/model/my_qwen3_lora_model`에 저장됩니다. 이 예제는 약 50개의 문장으로 파인 튜닝하는 학습 실습이며, 일반적인 대화형 모델처럼 답변하도록 보장하지 않습니다. GPU 사용률은 작업 관리자에서 3D 그래프 대신 CUDA/Compute 그래프를 선택하거나 `nvidia-smi`로 확인하세요.

---

## 🔐 API 키와 보안

API 키나 Hugging Face 토큰이 필요한 예제는 각 스크립트가 읽는 환경 변수 이름을 확인하고 로컬 환경에 설정하세요. 토큰 값은 소스 코드나 공개 저장소에 입력하거나 공유하지 마세요.

---

## 🗂️ 저장소 둘러보기

- `python_project`: 도시 정보 API와 데이터베이스를 사용하는 별도 프로젝트 예제
- `AutoCommitPush.exe`, `auto-commit-push.py`: 저장소 변경 사항의 자동 커밋·푸시를 위한 Windows 프로그램과 소스

> 학습 자료와 실행 환경은 계속 추가·변경될 수 있으므로, 각 예제의 코드 주석도 함께 확인하세요.
