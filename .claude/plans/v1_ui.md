# v1 — 검증 3·5단계 + 문제풀이 UI

> 로드맵 목표: 검증 파이프라인 3·5단계 추가, 실제로 풀 수 있는 완성된 형태.

## 완료 기준

- [ ] 검증 3단계: 교차 검증 (다른 모델이 정답 확인)
- [ ] 검증 5단계: 기출 유사도 (임베딩 비교)
- [ ] FE: 풀이 플로우 완성 (정오 피드백, 해설 표시)
- [ ] 문제 뱅크에 검증된 문제 적재 데모 가능

## 주요 작업

- `validators/cross_validation.py` — LLM 교차 검증
- `validators/similarity_check.py` — pgvector 임베딩 유사도
- FE 문제풀이 UI 완성
- 숙련도·오답노트 API 추가

## 문제 유형(questionType) — 앱/웹 분리와 연동

> 근거: `platform_strategy.md` (앱=말문제, 웹=계산문제). 말문제는 **별도 플랜이 아니라
> `QUESTIONS`의 유형 속성**으로 다룬다.

- `QUESTIONS`에 `questionType` + `isAiGenerated` 컬럼 추가 → **완료** (feat/anon_sessions)
  - `questionType`: `VERBAL`(말문제·서술형) / `CALCULATION`(계산문제·수식 적용형)
  - `isAiGenerated`: `true`(AI 생성) / `false`(기출, 인간 출제)
  - 두 축이 독립: 기출 계산문제 = `questionType=CALCULATION, isAiGenerated=false`
- 서빙 시 필터: 말문제 진입 → `questionType=VERBAL`, 기출 진입 → `isAiGenerated=false`.
- **반복학습(오답노트·간격반복)은 유형 무관 공통** — 말문제/계산 구분 없이 동일하게 복습.
- 유의: 계산문제는 검증 2단계(코드 채점)로 신뢰도 확보가 되지만, 말문제는 그 방식이 안 통한다.
  말문제 생성·검증 신뢰도 전략은 열린 과제(`platform_strategy.md`).

## 전략 시트 개편 (v1 신규)

> 배경: v0에서 홈 "전략 수정" 바텀시트를 주요 학습 개념(multi-select) + 반드시 맞힐 영역(single-select)으로 구현.
> v1에서는 "비집중 영역" 섹션이 추가된다.

### 비집중 영역

전문직 시험 특성상 특정 개념을 의도적으로 학습에서 제외하는 전략.

**FE:**
- 전략 시트에 섹션 추가: "비집중 영역" (multi-select chips, 개념 단위)
- 주요 학습 개념과 겹치면 경고 표시 (동일 개념을 집중/비집중 동시 선택 불가)

**BE:**
- `SKIP_PLAN` 테이블 신규 추가 — STUDY_PLAN과 동일한 패턴 `(userId, conceptId, createdAt)`
  - `USER.skippedConceptIds` JSON 컬럼 방식은 사용하지 않음 (JOIN 쿼리 비효율, STUDY_PLAN과 불일치)
- `PUT /skip-plan` — 전체 교체 방식 (PUT /study-plan과 동일한 인터페이스)
- `GET /questions`에 `excludeConceptIds` 파라미터 추가: 말문제·실전 기출 모드에서 비집중 영역 개념 문제 제외
- **단, 오답노트 복습(`GET /review/wrongnotes`, `GET /wrongnotes`)은 비집중 영역 무관** — 이미 틀린 문제는 무조건 복습

**스키마 변경 발생** → `git.md` 절차 준수 (orm.py 수정 → 마이그레이션 → ERD 동기화)

---

## 선행 조건

- v0 완료 후 시작
- **앱/웹 분리가 선행** — 플랫폼별 문제 유형 서빙은 웹(Next.js) 분리 이후 온전해진다.
