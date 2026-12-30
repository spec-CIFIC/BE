diff --git a/README.md b/README.md
index ad0c04f..e572328 100644
--- a/README.md
+++ b/README.md
@@ -1,75 +1,85 @@
-# 🐬 CIFIC — specIFIC
+<div align="center">
 
-> 인강·교재로 배운 내용을, 내 약점만 골라 AI가 무한히 문제로 뽑아주고,
-> 오답노트까지 자동으로 만들어주는 복습·연습 파트너.
->
-> 첫 타깃 시험: **CPA(공인회계사)**
+# 🐬 CIFIC
 
----
+### 기술은 더 똑똑하게, 공부는 더 본질적으로.
 
-## 우리가 푸는 문제
+약한 곳은 CIFIC이 찾고, 오늘 풀 문제도 CIFIC이 골라요.<br>
+수험생은 푸는 데만 집중하세요.
 
-자격시험 수험생이 실제로 겪는 세 가지 고통:
+</div>
 
-| 고통 | 현실 |
-|---|---|
-| **막막함** | 어디가 약한지 스스로 알기 어렵고, 정보는 커뮤니티에 흩어져 있다 |
-| **오답노트 수작업** | 거의 모든 수험생이 손으로 오답노트를 만든다 |
-| **약점 반복량 부족** | 기출은 유한하고, 좋은 문제는 강사에게 큰돈을 내야 한다 |
+> CIFIC은 출시를 준비하고 있어요. 여기에는 우리가 만들어 가는 서비스를 담았어요.
 
-기존 인강·교재는 "가르치기"는 잘합니다. 하지만 **개인의 약점을 진단하고 그 지점만 무한 반복시키는 기능**은 비어 있습니다. **그 빈자리가 CIFIC의 자리입니다.**
+<!-- 앱 화면 캡처나 시안을 docs/images에 넣고 이 주석을 푸세요.
+<p align="center">
+  <img src="docs/images/home.png" width="240" alt="오늘의 복습이 보이는 홈 화면">
+  <img src="docs/images/report.png" width="240" alt="약점 진단 결과 화면">
+  <img src="docs/images/wrongnote.png" width="240" alt="오답노트 화면">
+</p>
+-->
 
----
+## 푸는 시간보다 고르는 시간이 길지 않나요?
 
-## 솔루션
+- 문제집에 별표는 가득한데, 오늘 뭘 다시 풀지 고르다 시간이 가요.
+- 오답노트를 만드느라 정작 문제 풀 시간이 모자라요.
+- 분명 맞혔던 문제를 한 달 뒤에 또 틀려요.
 
-CIFIC은 인강·교재의 **대체재가 아니라 보완재**입니다.
+CIFIC은 이 시간을 없애고, 그만큼 더 풀 수 있게 해 드려요.
 
-> "이걸로 공부해라"가 아니라, "네가 약한 부분만 여기서 무한 반복해라."
+## CIFIC이 바꾸는 복습
 
-**CIFIC이 하는 일 세 가지:**
+### 짐작하지 말고, 확인하세요
 
-1. **약점 진단** — 내 풀이 기록을 분석해 어떤 개념이 약한지 짚어준다
-2. **맞춤 문제 무한 생성** — 그 약점만 겨냥한 문제를 AI가 계속 만들어준다
-3. **자동 오답노트** — 틀리면 왜 틀렸는지 분석해 오답노트를 자동으로 쌓아준다
+**약점 진단** · 풀이 기록에서 약한 개념을 찾고 틀린 이유까지 짚어 드려요. 개념을 몰랐는지, 계산에서 실수했는지, 조건을 놓쳤는지 알 수 있어요.
 
----
+### 오늘 풀 것만, 딱 한 세트
 
-## 왜 CPA·회계부터인가
+**맞춤 학습지** · 자꾸 틀리는 문제와 오래 안 본 개념을 모아 한 세트로 드려요. 앱에서 풀어도 되고, 출력해서 종이에 풀어도 돼요.
 
-취향이 아니라 **기술적으로 성립하기 때문**입니다.
+### 틀리는 순간, 정리는 끝
 
-회계·세무의 계산 문제(감가상각·원가계산·세액계산)는 답이 딱 떨어집니다. 즉, AI가 문제를 제대로 만들었는지 **코드로 채점**할 수 있습니다.
+**자동 오답노트** · 틀린 문제가 저절로 쌓여요. 메모를 남기고, 다시 볼 문제에는 별표만 하세요.
 
-> 💡 **핵심 통찰: 생성은 못 믿어도, 검증(채점)은 믿을 수 있다.**
-> 이것이 CIFIC이 정확도를 자신하는 근거입니다.
+### 잊기 직전에, 다시
 
----
+**오늘의 복습** · 맞힌 문제는 점점 뜸하게, 틀린 문제는 바로 다음 날 다시 보여 드려요.
 
-## 신뢰를 어떻게 보장하나
+### 막힌 곳은 풀이에서 보여요
 
-AI가 만든 문제를 그대로 내보내지 않습니다. 모든 문제는 **5개의 관문**을 통과합니다.
+**손풀이 비교** · 합격자의 손풀이를 내 풀이와 나란히 놓고, 어느 줄에서 막혔는지 찾아보세요.
 
-| 단계 | 검증 내용 |
-|---|---|
-| 1. 구조 검증 | 선지 개수, 정답 존재, 해설 누락 등 형식 |
-| 2. 계산 검증 **(핵심)** | 풀이 코드를 실행해 주장한 정답과 대조 |
-| 3. 교차 검증 | 정답을 숨기고 다른 AI가 풀게 해 답 일치 여부 확인 |
-| 4. 근거 대조 | 해설이 실제 조문·기준과 맞는지 (개정 세법 오류 방지) |
-| 5. 기출 유사도 | 기출과 너무 비슷하면 폐기 (저작권 보호) |
+### 시험장엔 한 권만
 
----
+**나만의 문제집** · 끝까지 헷갈린 문제만 모아 한 권으로 만들어요. 남은 날에 맞춰 빼고 더한 뒤 출력하세요.
+
+## 이렇게 공부해요
+
+```mermaid
+flowchart LR
+  A["약점 진단"] --> B["맞춤 학습지"] --> C["자동 오답노트"] --> D["오늘의 복습"]
+  D --> B
+  D --> E["시험 직전<br>나만의 문제집"]
+```
 
-## 로드맵
+풀수록 기록이 쌓이고, 다음 학습지가 나에게 더 맞춰져요.
 
-| 버전 | 목표 |
-|---|---|
-| **v0** | 생성 → 코드 실행 → 대조 루프 데모 |
-| **v1** | 실제로 풀 수 있는 형태 |
-| **v2** | 자동 승인율 % 측정 가능 |
-| **v3** | 플라이휠 가동, 소규모 베타 |
-| 이후 | CPA 전과목 → 세무사 → 관세사 확장 |
+## CIFIC의 약속
+
+- **교재와 강의를 대신하지 않아요.** 강의가 끝난 뒤의 복습을 맡아요.
+- **종이로 공부해도 괜찮아요.** 쓰던 방식은 그대로 두고, 고르는 수고만 덜어 드려요.
+- **검수한 문제만 드려요.** 정답과 해설을 확인하지 않은 문제는 내보내지 않아요.
+
+## 누구를 위한 서비스인가요?
+
+CPA 1차 수험생부터 시작해요. 그다음 CPA 2차와 세무사 시험으로 넓혀 갈 거예요.
 
 ---
 
-> 🐬 **CIFIC은 수험생이 약점만 무한히 연습하도록 돕고, 그 문제의 정확성을 코드로 증명하는, 자격시험을 위한 AI 복습·연습 파트너입니다.**
+<div align="center">
+
+**고르는 건 CIFIC이, 푸는 건 당신이.**
+
+[어떻게 만들고 있나요? 개발 문서 보기](docs/DEVELOPMENT.md)
+
+</div>
diff --git a/docs/CONVENTION.md b/docs/CONVENTION.md
new file mode 100644
index 0000000..d8dfaed
--- /dev/null
+++ b/docs/CONVENTION.md
@@ -0,0 +1,64 @@
+# 브랜치와 커밋 규칙
+
+## 브랜치 전략
+- main: 배포용
+- dev: 개발 통합
+- feature/*: 기능 개발 브랜치
+
+##  커밋 컨벤션
+
+#### 1. 커밋 유형 지정
+
+| 커밋 유형 | 의미 |
+| --- | --- |
+| `feat` | 새로운 기능 추가 |
+| `fix` | 버그 수정 |
+| `docs` | 문서 수정 |
+| `style` | 코드 formatting, 세미콜론 누락, 코드 자체의 변경이 없는 경우 |
+| `refactor` | 코드 리팩토링 |
+| `test` | 테스트 코드, 리팩토링 테스트 코드 추가 |
+| `chore` | 패키지 매니저 수정, 그 외 기타 수정 ex) .gitignore |
+| `design` | CSS 등 사용자 UI 디자인 변경 |
+| `comment` | 필요한 주석 추가 및 변경 |
+| `rename` | 파일 또는 폴더 명을 수정하거나 옮기는 작업만인 경우 |
+| `remove` | 파일을 삭제하는 작업만 수행한 경우 |
+| `!BREAKING CHANGE` | 커다란 API 변경의 경우 |
+| `!HOTFIX` | 급하게 치명적인 버그를 고쳐야 하는 경우 |
+
+> feat: 로그인 기능 구현
+> 
+> -Google, Kakao 소셜 로그인 기능 구현 <br>
+> -OAuthProvider 분리 작업 수행
+
+#### 2. 제목과 본문을 빈행으로 분리
+
+- 커밋 유형 이후 제목은 영어로 본문은 한글로 작성하여 내용이 잘 전달될 수 있도록 할 것
+- 본문에는 변경한 내용과 이유 설명 (어떻게보다는 무엇 & 왜를 설명)
+
+#### 3. 제목 첫 글자는 대문자로, 끝에는 `.` 금지
+
+#### 4. 제목은 영문 기준 50자 이내로 할 것
+
+#### 5. 자신의 코드가 직관적으로 바로 파악할 수 있다고 생각하지 말자
+
+#### 6. 여러가지 항목이 있다면 글머리 기호를 통해 가독성 높이기
+
+## 태그 네이밍(릴리즈 태깅 규칙)
+
+> v{MAJOR}.{MINOR}.{PATCH}
+
+- MAJOR: 호환성 깨지는 변경 (ex. API 구조 변경)
+
+- MINOR: 새로운 기능 추가 (하위 호환 유지)
+
+- PATCH: 버그 수정, 작은 개선
+
+예시:
+
+`v0.1.0` → 초기 데모 버전
+
+`v1.0.0` → 정식 서비스 첫 배포
+
+`v1.1.0` → 새로운 기능 추가
+
+`v1.1.1` → 버그 패치
diff --git a/docs/DEVELOPMENT.md b/docs/DEVELOPMENT.md
new file mode 100644
index 0000000..cd37fa4
--- /dev/null
+++ b/docs/DEVELOPMENT.md
@@ -0,0 +1,84 @@
+# CIFIC 개발 문서
+
+이 저장소는 CIFIC의 API 서버입니다. 기획, 설계, 앱, 서버를 혼자 개발했습니다. 서비스 소개는 [README](../README.md)에 있습니다.
+
+지금은 가입 전 자가진단, 문제 풀이, 오답노트, 복습 추천까지 구현되어 있습니다.
+
+## 구조
+
+```mermaid
+flowchart LR
+  App["앱 (Expo)"] -->|로그인| Auth["Supabase Auth"]
+  App -->|"요청 + 토큰"| Router
+  subgraph Server["FastAPI"]
+    Router --> Service --> Repository
+  end
+  Repository --> DB[("PostgreSQL")]
+```
+
+- **Router**는 요청과 응답, **Service**는 업무 규칙과 커밋, **Repository**는 DB 조회와 저장을 맡습니다.
+- 로그인 토큰은 Supabase의 공개키로 검증합니다.
+
+| 영역 | 기술 |
+| --- | --- |
+| 서버 | Python 3.11, FastAPI, SQLAlchemy 2 (async), Alembic |
+| 데이터 | PostgreSQL |
+| 인증 | Supabase Auth |
+| 앱 | Expo, React Native, TypeScript |
+
+문서: [API 명세](API) · [ERD](ERD/MVP_ERD.md) · [앱 연동 가이드](fe-integration.md) · [커밋 규칙](CONVENTION.md)
+
+## 해결한 문제
+
+### 1. 풀이는 저장됐는데 오답노트는 빠질 수 있었다
+
+- **문제:** 풀이를 한 번 제출하면 풀이 기록, 숙련도, 오답노트를 저장합니다. Repository마다 따로 커밋하고 있어서, 중간에 실패하면 일부만 남을 수 있었습니다.
+- **해결:** Repository에서 커밋을 없애고, Service가 세 가지를 모두 저장한 뒤 한 번만 커밋하도록 바꿨습니다.
+- **감수한 점:** Service가 DB 세션을 직접 알게 됩니다.
+- **배운 점:** 커밋은 데이터를 저장하는 계층이 아니라, 사용자의 행동 하나가 어디서 끝나는지 아는 계층이 해야 합니다.
+
+### 2. 누적 정답률은 지금 실력을 보여 주지 못했다
+
+- **문제:** 처음 10번을 틀린 뒤 20번을 연달아 맞혀도 누적 정답률은 67%입니다. 이미 익힌 개념이 계속 약점처럼 보입니다.
+- **해결:** 최근 결과에 더 큰 비중을 두는 지수 이동 평균(EMA)으로 숙련도를 계산합니다. 같은 상황에서 숙련도는 0.99를 넘습니다.
+
+  ```text
+  새 숙련도 = 0.3 × 이번 결과(정답 1, 오답 0) + 0.7 × 이전 숙련도
+  ```
+
+- **감수한 점:** 첫 문제를 틀리면 0에서 시작합니다. 0.3이라는 값은 사용 기록이 쌓이면 다시 조정할 계획입니다.
+
+### 3. "집중할 개념"과 "약한 개념"은 다른 정보였다
+
+- **문제:** 집중할 개념을 숙련도 테이블의 컬럼으로 두면, 아직 한 번도 풀지 않은 개념은 고를 수 없습니다. 숙련도 행이 없기 때문입니다.
+- **해결:** 사용자가 정한 전략은 `STUDY_PLAN`, 서버가 측정한 값은 `MASTERY`로 나눴습니다.
+- **감수한 점:** 테이블과 조인이 하나씩 늘어납니다.
+
+## 사용자를 만나고 바뀐 것
+
+휴대폰 앱이 먼저라고 생각했는데, 면담해 보니 공부할 때 노트북만 쓰는 수험생이 많았습니다. 그래서 앱은 이동 중에 푸는 이론 문제를, 웹은 책상에서 푸는 계산 문제를 맡도록 계획을 나눴습니다.
+
+## 실행 방법
+
+PostgreSQL에 빈 데이터베이스를 만들고, 프로젝트 폴더에 `.env` 파일을 만듭니다.
+
+```bash
+DATABASE_URL=postgresql+asyncpg://사용자:비밀번호@localhost:5432/cific
+SUPABASE_URL=https://프로젝트.supabase.co
+```
+
+```bash
+conda env create -f environment.yml
+conda activate cific
+alembic upgrade head            # 테이블 만들기
+python scripts/seed_mock.py     # 예시 문제 넣기 (선택)
+uvicorn app.main:app --reload
+```
+
+서버가 켜지면 <http://localhost:8000/docs>에서 API를 직접 호출해 볼 수 있습니다. 테스트는 `python -m pytest`로 실행합니다.
+
+## 다음 단계
+
+- 오답 원인을 AI로 진단하는 기능
+- 종이로 풀 수 있는 맞춤 학습지와 나만의 문제집 출력
+- 합격자 손풀이 비교
diff --git a/requirements.txt b/requirements.txt
index eddbaa4..3719473 100644
--- a/requirements.txt
+++ b/requirements.txt
@@ -1,6 +1,6 @@
 fastapi[standard]>=0.110.0
 uvicorn[standard]>=0.29.0
-sqlalchemy>=2.0.0
+sqlalchemy[asyncio]>=2.0.0
 alembic>=1.13.0
 asyncpg>=0.29.0
 pgvector>=0.2.5
diff --git a/tests/test_question_filter.py b/tests/test_question_filter.py
index 263882c..e198e28 100644
--- a/tests/test_question_filter.py
+++ b/tests/test_question_filter.py
@@ -28,32 +28,32 @@ def make_service():
 
 def test_filter_verbal_sets_question_type_and_past_exam():
     svc, repo = make_service()
-    run(svc.list_questions(None, None, "verbal", 20, 0))
+    run(svc.list_questions(None, "verbal", 20, 0))
     _, kwargs = repo.find_approved.call_args
     args = repo.find_approved.call_args.args
-    # find_approved(subject_id, concept_id, question_type, past_exam, limit, offset)
-    assert args[2] == "VERBAL"   # question_type
-    assert args[3] is True       # past_exam
+    # find_approved(concept_id, question_type, past_exam, limit, offset)
+    assert args[1] == "VERBAL"   # question_type
+    assert args[2] is True       # past_exam
 
 
 # ── filter=past_exam ───────────────────────────────────────────────────────────
 
 def test_filter_past_exam_sets_no_type_but_past_exam():
     svc, repo = make_service()
-    run(svc.list_questions(None, None, "past_exam", 20, 0))
+    run(svc.list_questions(None, "past_exam", 20, 0))
     args = repo.find_approved.call_args.args
-    assert args[2] is None       # question_type — 전범위이므로 타입 제한 없음
-    assert args[3] is True       # past_exam
+    assert args[1] is None       # question_type — 전범위이므로 타입 제한 없음
+    assert args[2] is True       # past_exam
 
 
 # ── filter=None (필터 없음) ────────────────────────────────────────────────────
 
 def test_no_filter_returns_all_including_ai():
     svc, repo = make_service()
-    run(svc.list_questions(None, None, None, 20, 0))
+    run(svc.list_questions(None, None, 20, 0))
     args = repo.find_approved.call_args.args
-    assert args[2] is None       # question_type
-    assert args[3] is False      # past_exam — AI 생성 포함 전체
+    assert args[1] is None       # question_type
+    assert args[2] is False      # past_exam — AI 생성 포함 전체
 
 
 # ── 잘못된 filter 값 ────────────────────────────────────────────────────────────
@@ -61,5 +61,5 @@ def test_no_filter_returns_all_including_ai():
 def test_invalid_filter_raises_exception():
     svc, _ = make_service()
     with pytest.raises(CificException) as exc_info:
-        run(svc.list_questions(None, None, "invalid_value", 20, 0))
+        run(svc.list_questions(None, "invalid_value", 20, 0))
     assert exc_info.value.error_code.code == "INVALID_FILTER"
