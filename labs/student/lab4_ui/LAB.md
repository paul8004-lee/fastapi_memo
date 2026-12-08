# LAB 4 · 화면 붙이기 (fetch)

원본 폴더: `04_FASTAPIMEMOADVANCE`  
로그인·회원가입 폼과 메모 관리 화면에서 JavaScript fetch 로 API 를 호출합니다.

## 학습 목표

- 서버 렌더링(Jinja2)과 API 호출(fetch)의 역할을 나눈다
- `fetch` 로 JSON 을 POST·PUT·DELETE 한다
- 개발자 도구 Network 탭에서 요청·응답·쿠키를 확인한다

## 실습 단계

| STEP   | 파일       | 할 일                               |
| ------ | ---------- | ----------------------------------- |
| STEP 1 | main.py    | `memos.html` 에 `username` 넘기기   |
| STEP 2 | home.html  | 로그인 폼 → `fetch POST /login`     |
| STEP 3 | home.html  | 회원가입 폼 → `fetch POST /signup`  |
| STEP 4 | memos.html | 메모 추가 `POST /memos/` → 새로고침 |
| STEP 5 | memos.html | 메모 수정 `PUT /memos/{id}`         |
| STEP 6 | memos.html | 메모 삭제 `DELETE /memos/{id}`      |
| STEP 7 | memos.html | 로그아웃 `POST /logout` → 홈으로    |

## 실행

```bash
cd labs/student/lab4_ui
uvicorn main:app --reload
# http://127.0.0.1:8000/ → 회원가입 → 로그인 → '내 메모 보기 →'
# F12 → Network 탭을 열어 두고 버튼을 눌러 보기
python check_lab.py
```

## 확인

- [ ] 회원가입·로그인 alert 이 뜬다
- [ ] 메모 추가 후 카드가 나타난다
- [ ] 수정 아이콘 → 편집 → 다시 누르면 저장된다
- [ ] 로그아웃하면 홈으로 이동하고 `/memos/` 는 401
- [ ] `python check_lab.py` 3 / 3 통과

## 자주 나는 오류

| 증상                                 | 원인 · 해결                                                                                  |
| ------------------------------------ | -------------------------------------------------------------------------------------------- |
| 로그인 실패인데 alert 이 `undefined` | 실패 응답은 `{"detail": ...}` 라 message 가 없습니다. LAB 5 에서 상태 코드로 나눠 처리합니다 |
| POST 가 422                          | `headers: {'Content-Type': 'application/json'}` 누락 또는 `JSON.stringify` 누락              |
| 버튼을 눌러도 반응 없음              | F12 → Console 의 JavaScript 오류 확인 (함수 이름 오타, 괄호 짝)                              |
| 아이콘이 네모로 보임                 | Font Awesome CDN 을 못 불러온 경우입니다. 인터넷 연결 확인                                   |
