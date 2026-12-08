# LAB 3 · 내 메모만 보기

`03_FASTAPIMEMO`  
메모에 작성자를 연결하고, 로그인한 사람의 메모만 조회·수정·삭제되게 합니다.

## 학습 목표

- `ForeignKey` 와 `relationship` 으로 테이블을 연결한다
- 인증 검사를 `get_current_user` 의존성으로 재사용한다
- 소유자 필터로 남의 메모 접근을 404 로 막는다

## 실습 단계

| STEP   | 파일                 | 할 일                                                |
| ------ | -------------------- | ---------------------------------------------------- |
| STEP 1 | main.py              | `Memo.user_id` 외래 키, nullable=False, relationship |
| STEP 2 | main.py              | `get_current_user()` 의존성 (401/404)                |
| STEP 3 | main.py              | 생성 시 `user_id=user.id`                            |
| STEP 4 | main.py · memos.html | 내 메모만 조회 → `memos.html` 렌더링, 템플릿 for 문  |
| STEP 5 | main.py              | 수정·삭제에 `Memo.user_id == user.id` 조건           |

## 실행

```bash
cd labs/student/lab3_memo
uvicorn main:app --reload
# /docs: signup → login → POST /memos/ 2개
# 브라우저 새 탭: http://127.0.0.1:8000/memos/
python check_lab.py
```

## 확인

- [ ] 로그인 전 `POST /memos/` 는 401
- [ ] 다른 계정으로 로그인하면 내 메모가 보이지 않는다
- [ ] 남의 메모 id 로 PUT/DELETE 하면 404
- [ ] `python check_lab.py` 6 / 6 통과

## 자주 나는 오류

| 증상                                   | 원인 · 해결                                                                                                            |
| -------------------------------------- | ---------------------------------------------------------------------------------------------------------------------- |
| MySQL: `Unknown column 'memo.user_id'` | create_all 은 기존 테이블을 바꾸지 않습니다. 실습용이면 `DROP TABLE memo;` 후 재실행 (실무에서는 Alembic 마이그레이션) |
| `/memos/` 가 브라우저에서 401 JSON     | 같은 브라우저에서 /docs 로 로그인했는지 확인. 시크릿 창은 쿠키가 따로입니다                                            |
| 템플릿에 아무것도 안 나옴              | context 키 이름(`memos`)과 템플릿 변수 이름이 같은지 확인                                                              |
