# LAB 5 · 예외 처리와 마무리

원본 폴더: `05_FASTAPIMEMOFINAL`  
실패 상황을 정해진 모양으로 알리고, 화면에서 성공·실패를 구분해 처리합니다.

## 학습 목표

- 중복 가입을 400 으로 막고 DB 오류는 rollback 후 500 으로 알린다
- 비로그인 페이지 접근을 303 Redirect 로 처리한다
- fetch 응답의 status 로 성공·실패를 나눠 사용자에게 보여 준다

## 실습 단계

| STEP   | 파일      | 할 일                                                 |
| ------ | --------- | ----------------------------------------------------- |
| STEP 1 | main.py   | 중복 username → 400                                   |
| STEP 2 | main.py   | commit 을 try/except, 실패 시 rollback + 500          |
| STEP 3 | main.py   | 로그인 실패 메시지 `로그인을 실패했습니다.`           |
| STEP 4 | main.py   | 비로그인 `GET /memos/` → `RedirectResponse("/", 303)` |
| STEP 5 | home.html | 로그인 응답 status 분기 + 성공 시 /memos/ 이동        |
| STEP 6 | home.html | 회원가입 응답 status 분기                             |

## 실행

```bash
cd labs/student/lab5_final
uvicorn main:app --reload
# 같은 이름으로 두 번 가입, 틀린 비밀번호 로그인, 로그아웃 후 /memos/ 직접 입력
python check_lab.py
```

## 확인

- [ ] 중복 가입 시 '이미 동일 사용자 이름이…' alert
- [ ] 틀린 비밀번호 시 '로그인을 실패했습니다.' alert
- [ ] 로그인 성공 시 자동으로 내 메모 화면
- [ ] 로그아웃 후 `/memos/` 주소를 쳐도 홈으로 이동
- [ ] `python check_lab.py` 5 / 5 통과

## 자주 나는 오류

| 증상                                  | 원인 · 해결                                                                  |
| ------------------------------------- | ---------------------------------------------------------------------------- |
| 성공했는데도 실패 alert               | 응답 status 가 200 인지 확인. 다른 코드를 성공으로 쓰려면 `response.ok` 사용 |
| rollback 후에도 다음 요청이 계속 실패 | except 안에서 rollback 을 했는지, 예외를 다시 raise 했는지 확인              |
| 303 대신 307                          | `RedirectResponse` 기본값이 307 입니다. `status_code=303` 을 명시            |
