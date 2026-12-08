"""LAB 자동 점검 (완성본 · 수정하지 않음)   실행: 이 폴더에서  python check_lab.py
점검은 '점검 전용' MySQL DB(my_memo_app_test)에서 테이블을 새로 만들어 진행하므로
수업용 DB(my_memo_app)의 데이터에는 영향이 없습니다. (setup_mysql.sql 로 미리 생성)"""
import os
import sys
import warnings

warnings.filterwarnings("ignore")
os.environ["DATABASE_URL"] = os.getenv(
    "CHECK_DATABASE_URL",
    "mysql+pymysql://hyundai:hyundai@localhost:3306/my_memo_app_test?charset=utf8mb4",
)

try:
    from fastapi.testclient import TestClient  # noqa: E402

    import main  # noqa: E402  (import 할 때 create_all 로 테이블 생성)
except Exception as e:  # noqa: BLE001
    if "OperationalError" in type(e).__name__ or "Can't connect" in str(e) or "Access denied" in str(e) or "Unknown database" in str(e):
        print("[점검 불가] 점검용 MySQL DB 에 접속하지 못했습니다.")
        print(f"  {type(e).__name__}: {str(e).splitlines()[0][:160]}")
        print("  ① MySQL 서버 실행 여부  ② setup_mysql.sql 로 my_memo_app_test 와 hyundai 계정 생성 여부를 확인하세요.")
        sys.exit(1)
    raise

if hasattr(main, "engine"):
    # 점검 DB 를 깨끗하게: 모든 테이블을 지우고(외래 키 순서 고려) 이 LAB 구조로 다시 생성
    from sqlalchemy import MetaData

    _old = MetaData()
    _old.reflect(bind=main.engine)
    _old.drop_all(bind=main.engine)
    main.Base.metadata.create_all(bind=main.engine)

results = []


def check(name, fn):
    try:
        fn()
        results.append((name, True, ""))
    except NotImplementedError as e:
        results.append((name, False, f"미완성: {e}"))
    except AssertionError as e:
        results.append((name, False, str(e)))
    except Exception as e:  # noqa: BLE001
        results.append((name, False, f"{type(e).__name__}: {str(e).splitlines()[0][:200] if str(e) else ''}"))


def report():
    for name, ok, msg in results:
        print(f"{'PASS' if ok else 'FAIL'}  {name}" + ("" if ok else f"\n      → {msg}"))
    print(f"\n결과: {sum(ok for _, ok, _ in results)} / {len(results)} 통과")
    if hasattr(main, "engine"):
        main.engine.dispose()

# ----------------------------------------------------------------------


def js_code(path):
    """템플릿에서 // 주석 줄을 뺀 코드만 (설명 주석 속 예시 코드에 속지 않도록)"""
    text = open(path, encoding="utf-8").read()
    return "\n".join(l for l in text.splitlines() if not l.strip().startswith("//"))

client = TestClient(main.app)


def t1():
    client.post("/signup", json={"username": "net", "email": "n@t.com", "password": "pw"})
    assert client.post("/login", json={"username": "net", "password": "pw"}).status_code == 200, "로그인 실패"
    client.post("/memos/", json={"title": "첫 메모", "content": "내용"})
    r = client.get("/memos/")
    assert r.status_code == 200, f"상태 코드 {r.status_code}"
    assert 'id="title-1"' in r.text, "메모 카드가 렌더링되지 않았습니다"
    head = r.text[r.text.index('class="header-bar"'):r.text.index('class="header-bar"') + 600]
    assert "net" in head, "헤더에 사용자 이름이 보이지 않습니다 (username 을 context 에 넘겼나요?)"


def t2_3():
    code = js_code("templates/home.html")
    assert "fetch('/login'" in code or 'fetch("/login"' in code, "home.html: POST /login fetch 가 없습니다"
    assert "fetch('/signup'" in code or 'fetch("/signup"' in code, "home.html: POST /signup fetch 가 없습니다"
    assert code.count("JSON.stringify(data)") >= 2, "home.html: body 에 JSON.stringify(data) 가 필요합니다"


def t4_7():
    code = js_code("templates/memos.html")
    need = {"추가 POST /memos/": "fetch('/memos/'", "수정 PUT": "'PUT'", "삭제 DELETE": "'DELETE'", "로그아웃": "fetch('/logout'"}
    missing = [k for k, v in need.items() if v not in code]
    assert not missing, f"memos.html 에 없는 동작: {missing}"


check("STEP 1  헤더에 username 표시", t1)
check("STEP 2~3  home.html 로그인·회원가입 fetch", t2_3)
check("STEP 4~7  memos.html 추가·수정·삭제·로그아웃 fetch", t4_7)
report()
print("※ 화면 동작은 브라우저에서 직접 확인하세요: 회원가입 → 로그인 → 내 메모 보기 → 추가·수정·삭제 → 로그아웃")
