# LAB 2 · 회원가입 · 로그인 · 세션

원본 폴더: `02_FASTAPILOGIN`  
비밀번호를 해시로 저장하고, 로그인 상태를 세션 쿠키로 유지합니다.

## 학습 목표

- bcrypt 로 비밀번호를 해시·검증한다
- `SessionMiddleware` 로 로그인 상태를 쿠키에 담는다
- 인증 실패를 `HTTPException(401)` 로 알린다

## 실습 단계

| STEP   | 파일    | 할 일                                        |
| ------ | ------- | -------------------------------------------- |
| STEP 1 | main.py | `SessionMiddleware` 등록                     |
| STEP 2 | main.py | `get_password_hash`·`verify_password`        |
| STEP 3 | main.py | `User` 모델, `UserCreate`·`UserLogin` 스키마 |
| STEP 4 | main.py | `POST /signup`                               |
| STEP 5 | main.py | `POST /login` (성공 시 세션 기록, 실패 401)  |
| STEP 6 | main.py | `POST /logout`                               |
| STEP 7 | main.py | `GET /me` 로그인 확인용                      |

## 실행

```bash
cd labs/student/lab2_login
uvicorn main:app --reload
# /docs: signup → login → me → logout → me(401)
python check_lab.py
```

## 확인

- [ ] DB 의 hashed_password 가 `$2b$` 로 시작한다
- [ ] 로그인 후 개발자 도구 → Application → Cookies 에 `session` 쿠키
- [ ] 로그아웃 후 `/me` 가 401
- [ ] `python check_lab.py` 6 / 6 통과

## 자주 나는 오류

| 증상                                                                              | 원인 · 해결                                                                   |
| --------------------------------------------------------------------------------- | ----------------------------------------------------------------------------- |
| `AssertionError: SessionMiddleware must be installed`                             | STEP 1 의 `app.add_middleware(...)` 가 빠졌습니다                             |
| `ModuleNotFoundError: itsdangerous`                                               | `pip install itsdangerous` (세션 서명에 필요)                                 |
| `AttributeError: module 'bcrypt' has no attribute '__about__'` 또는 72바이트 오류 | passlib 1.7.4 와 bcrypt 4.1 이상이 맞지 않습니다. `pip install bcrypt==4.0.1` |
| 같은 username 으로 두 번 가입하면 500                                             | unique 제약 위반입니다. LAB 5 에서 400 으로 바꿉니다                          |
