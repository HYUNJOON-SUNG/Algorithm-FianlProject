from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
import json
from sklearn.feature_extraction.text import TfidfVectorizer       # 텍스트 벡터화:TF-IDF 알고리즘
from sklearn.metrics.pairwise import cosine_similarity            # 유사도 분석:코사인 유사도
import os
from datetime import datetime

app = FastAPI()

# 네트워크 설정
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

# 프론트엔드 정적 파일 경로 설정
frontend_path = os.path.abspath(os.path.join(os.path.dirname(__file__), "../frontend"))
app.mount("/static", StaticFiles(directory=frontend_path), name="static")

@app.get("/")
def serve_index():
    return FileResponse(os.path.join(frontend_path, "index.html"))

# 데이터 로딩:공지사항 JSON 로드
with open("notice_data.json", "r", encoding="utf-8") as f:
    notices = json.load(f)  # 자료 구조:리스트(List[Dict])

# 전처리:공지 제목만 추출
titles = [notice["title"] for notice in notices]  # 자료 구조:리스트(List[str])

# 텍스트 벡터화:TF-IDF 알고리즘
vectorizer = TfidfVectorizer()
tfidf_matrix = vectorizer.fit_transform(titles)  # 자료 구조:희소 행렬(Sparse Matrix)

# 날짜 변환 함수
def parse_date(date_str):
    try:
        return datetime.strptime(date_str, "%Y-%m-%d")
    except:
        return datetime.min

# 정렬:퀵정렬 알고리즘 (날짜 기준 최신순)
def quicksort_notices(arr):  # 자료 구조:리스트(List[Dict])
    if len(arr) <= 1:
        return arr
    pivot = parse_date(arr[0]['date'])
    left = [x for x in arr[1:] if parse_date(x['date']) >= pivot]
    right = [x for x in arr[1:] if parse_date(x['date']) < pivot]
    return quicksort_notices(left) + [arr[0]] + quicksort_notices(right)

# 정렬:선택정렬 알고리즘 (유사도 기준 상위 5개 추출)
def selection_sort_indices(arr):  # 데이터 구조:리스트(List[Tuple[int, float]])
    indexed = list(enumerate(arr))
    n = len(indexed)
    for i in range(n):
        max_idx = i
        for j in range(i + 1, n):
            if indexed[j][1] > indexed[max_idx][1]:
                max_idx = j
        indexed[i], indexed[max_idx] = indexed[max_idx], indexed[i]
    return [idx for idx, _ in indexed]

# 캐시 구조:LRU 캐시 방식 (Deque 형태 - 앞에서 삽입, 뒤에서 삭제)
search_history = []  # 자료구조:디큐(Deque) 유사 구조 - 리스트로 구현된 앞삽입/뒤삭제 방식

# 캐시 갱신 로직:중복 제거 + 최신순 삽입 + 고정 크기 유지
def update_search_history(query):
    if query in search_history:
        search_history.remove(query)        # 중복 제거
    search_history.insert(0, query)         # 앞에서 삽입 (최근 사용 우선)
    if len(search_history) > 5:
        search_history.pop()                # 뒤에서 삭제 (오래된 항목 제거)

@app.get("/search")
def search(query: str):
    # 검색 기록 업데이트
    update_search_history(query)

    # 탐색:선형 탐색 알고리즘(검색기능)
    matched = [n for n in notices if query in n["title"]]  # 데이터 구조:리스트(List[Dict])

    # 정렬:퀵정렬 알고리즘 (최신순)
    matched = quicksort_notices(matched)

    if not matched:
        return {"matched": [], "similar": [], "history": search_history}

    # 기준 공지: 가장 최신 공지
    target_title = matched[0]["title"]
 
    # 텍스트 벡터화: TF-IDF 알고리즘
    target_vector = vectorizer.transform([target_title])

    # 유사도 분석: 코사인 유사도
    cosine_sim = cosine_similarity(target_vector, tfidf_matrix)[0]

    # 정렬:선택정렬 알고리즘 (유사도 기준 상위 5개)
    top_indices = selection_sort_indices(cosine_sim)[1:6]
    similar = [notices[i] for i in top_indices]  # 데이터 구조:리스트(List[Dict])

    return {
        "matched": matched,
        "similar": similar,
        "history": search_history  # 데이터 구조:리스트(List[str])
    }
