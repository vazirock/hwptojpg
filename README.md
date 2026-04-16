# 📄 HWP → JPG 변환기

한글 파일(HWP, HWPX)을 JPG 이미지로 변환해주는 프로그램입니다.

---

## ✨ 주요 기능

- HWP / HWPX 파일을 JPG 이미지로 변환
- PDF 중간 파일 자동 생성
- 여러 파일 한 번에 변환 가능 (다중 선택)
- 페이지별 JPG 파일로 저장

---

## 💻 실행 환경

- Windows 운영체제
- Python 3.x
- 한컴오피스(한글) 설치 필요

---

## ⚙️ 설치 방법

### 1단계: 필요한 파이썬 패키지 설치

명령 프롬프트(cmd)를 열고 아래 명령어를 실행하세요:

```
pip install -r requirements.txt
```

### 2단계: Poppler 설치

Poppler는 PDF를 이미지로 변환하는 데 필요한 프로그램입니다.

1. 아래 링크에서 최신 버전 다운로드  
   👉 https://github.com/oschwartz10612/poppler-windows/releases  
   (`Release-xx.xx.x-0.zip` 파일 다운로드)

2. 압축을 풀고, 아래 폴더 구조에 맞게 배치하세요:

```
📁 프로젝트 폴더 (hwptojpg.py가 있는 곳)
└── 📁 poppler
    └── 📁 Library
        └── 📁 bin
            ├── pdftoppm.exe
            └── (기타 파일들)
```

---

## ▶️ 사용 방법

1. `hwptojpg.py` 실행
2. 변환할 HWP / HWPX 파일 선택 (여러 개 동시 선택 가능)
3. JPG 파일을 저장할 폴더 선택
4. 변환 완료 후 저장 폴더가 자동으로 열림

---

## 📁 출력 파일 형식

변환된 JPG 파일은 페이지 번호가 붙어 저장됩니다.

```
예시) 문서이름_page1.jpg
     문서이름_page2.jpg
     문서이름_page3.jpg
```

---

## ❗ 자주 묻는 문제

**Q. "Unable to get page count" 오류가 발생해요**  
A. Poppler가 올바른 위치에 설치되지 않았을 수 있습니다. 위의 설치 방법을 다시 확인해주세요.

**Q. 한컴오피스가 없어도 되나요?**  
A. 아니요, HWP 파일 변환을 위해 한컴오피스(한글)가 반드시 설치되어 있어야 합니다.

---

## 📦 사용된 라이브러리

| 라이브러리 | 용도 |
|---|---|
| hwpwings | HWP 파일 처리 |
| pdf2image | PDF → 이미지 변환 |
| Pillow | 이미지 저장 |
| Poppler | PDF 렌더링 엔진 |

---

## 👤 개발자

- **설주무관(SScity)**
