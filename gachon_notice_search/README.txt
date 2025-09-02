[실행 환경]
- Python 3.10 이상
- Visual Studio Code

[패키지 설치]
pip install -r backend/requirements.txt

[실행 방법]
1. 터미널에서 backend 디렉토리로 이동 (cd backend)
2. 아래 명령어 입력
   uvicorn main:app --reload
3. 실행 후 http://localhost:8000 접속
   -> index.html 자동 표시

[기능 요약]
- 키워드 포함 공지사항 검색
- TF-IDF + 코사인 유사도 기반 유사 공지 추천
- 최근 검색어(최대 5개) 캐시 저장 및 표시

[데이터 출처]
가천대학교 전체공지: 가천대학교 홈페이지 공지사항 (https://www.gachon.ac.kr/kor/7986/subview.do)