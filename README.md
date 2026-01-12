# 가천대학교 공지사항 검색 및 추천 시스템 (Algorithm Final Project)

가천대학교 홈페이지의 전체 공지사항 데이터를 활용하여 사용자가 입력한 키워드에 맞는 공지를 검색하고, TF-IDF 알고리즘을 통해 유사한 공지사항을 추천해주는 시스템입니다. 다양한 알고리즘과 자료구조를 직접 구현하여 적용하였습니다.

## 기술 스택

### Backend
- Framework: FastAPI
- Library: scikit-learn (TF-IDF, Cosine Similarity), PyMySQL (기존 프로젝트 참고), Jose (JWT)
- Language: Python 3.10+

### Frontend
- Language: Vanilla JavaScript, HTML5, CSS3
- UI: Pagination (페이지네이션) 및 실시간 검색 기록 표시

---

## 핵심 알고리즘 및 자료구조

본 프로젝트는 학습된 알고리즘을 실제 기능에 적용하는 것을 목표로 하며, 다음과 같은 로직이 포함되어 있습니다.

### 1. 검색 및 탐색 (Search)
- 선형 탐색(Linear Search): 사용자가 입력한 키워드가 공지사항 제목에 포함되어 있는지 확인합니다.

### 2. 정렬 (Sorting)
- 퀵 정렬(Quick Sort): 검색된 결과를 날짜 기준(최신순)으로 정렬할 때 사용합니다. 분할 정복 알고리즘을 통해 효율적인 데이터 정렬을 수행합니다.
- 선택 정렬(Selection Sort): 추천 시스템에서 계산된 유사도 점수를 기준으로 상위 5개의 공지를 추출할 때 사용합니다.

### 3. 추천 시스템 (Recommendation)
- TF-IDF(Term Frequency-Inverse Document Frequency): 공지사항 제목들을 벡터화하여 단어의 중요도를 계산합니다.
- 코사인 유사도(Cosine Similarity): 벡터화된 데이터 간의 각도를 계산하여 검색 결과와 가장 유사한 의미를 가진 공지사항을 추천합니다.

### 4. 캐시 및 이력 관리 (Caching)
- LRU(Least Recently Used) 캐시: 최근 검색어 5개를 저장하며, 중복된 검색어가 들어올 경우 최신 순서로 갱신하고 오래된 항목을 삭제하는 Deque(Double-Ended Queue) 구조의 로직을 구현하였습니다.

---

## 주요 기능

- 공지사항 검색: 키워드를 포함하는 모든 공지를 최신순으로 반환합니다.
- 유사 공지 추천: 검색 결과 중 가장 최신 항목과 내용상 유사한 공지 5개를 추천합니다.
- 최근 검색어: 사용자가 최근에 검색한 키워드 5개를 캐시 형태로 저장하여 보여줍니다.
- 페이지네이션: 검색 결과가 많을 경우 한 페이지당 10개씩 나누어 표시합니다.

---

## 프로젝트 구조

- backend/: FastAPI 기반 서버 및 알고리즘 로직 (main.py, notice_data.json)
- frontend/: 검색 결과 및 추천 목록을 보여주는 웹 인터페이스 (index.html, script.js)
