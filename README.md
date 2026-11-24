# insta-blog-photos

호텔인스타 본점(INSTA HOTEL, 수원) 블로그 글 작성용 사진 모음.
AI(ChatGPT 등)에게는 아래 주소를 주고 글에 맞는 사진을 고르게 한다.

- 목록(사람·AI용): https://photos.instarhotel.com/
- 목록(JSON): https://photos.instarhotel.com/photos.json

## 사진 추가·설명 수정
1. `photos/`에 JPG 추가 (긴 변 1600px 권장, 파일명 예: room-deluxe-047.jpg)
2. `_작업용/recs.json`과 `captions.json`에 항목 추가/수정
3. `python make_index.py https://photos.instarhotel.com` 실행 → photos.json, index.html 재생성
