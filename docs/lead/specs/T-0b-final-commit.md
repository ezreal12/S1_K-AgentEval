[종류] 통합
[위험도] 낮음
(이 명세의 사본: docs/lead/specs/T-0b-final-commit.md — 지시문이 잘려 보이면 이 파일을 읽는다)

배경: 사용자가 작업을 일시 중단하면서 두 가지를 지시했다. (1) 지금까지 작업된 모든 내역을 git 에 커밋한다. (2) 다른 PC 에서 git clone 해 Claude Code 와 OpenCode 로 똑같이 작업할 수 있도록 환경, 스킬, 훅, 규칙 파일도 git 에 포함한다. 지금 .gitignore 는 .claude/skills/ 와 skills-lock.json 을 제외하고 있어 clone 하면 스킬이 따라오지 않는다. 또 .claude/ 아래 파일 3개(settings.json, hooks/lead-edit-guard.mjs, hooks/guard-check.mjs)는 사용자가 고친 채 커밋되지 않았다. 이 작업은 그것들과 총괄이 쓴 docs/lead/ 의 최신 내용을 dev 브랜치에 커밋한다.

AGENTS.md 는 워커가 .claude/ 와 docs/lead/ 를 수정하지 않는다고 적고 있다. 이 작업은 그 파일들의 내용을 고치지 않는다. 이미 있는 내용을 그대로 스테이지해 커밋할 뿐이며, 사용자가 직접 지시한 일이다.

대상: 저장소 루트, 현재 워크트리, 브랜치 dev.

변경: dev 브랜치에 커밋이 하나 더 생기고, git status --short 의 출력이 비어 있으면 끝이다.

해야 할 일:
1. git branch --show-current 가 dev 인지 확인한다. 아니면 아무것도 하지 말고 failed 로 보고한다.
2. .gitignore 에서 다음 두 줄만 지운다: .claude/skills/ 와 skills-lock.json. 다른 줄(.omo/, .orca-pod/, .claude/settings.local.json, runs/, undefined/, .venv/ 등)은 그대로 둔다.
3. 스테이지하기 전에 비밀값이 없는지 확인한다. .claude/ 아래 모든 파일과 skills-lock.json 과 docs/lead/ 아래 모든 파일에서 환경변수 MINIMAX_API_KEY 의 값과 환경변수 EXA_API_KEY 의 값이 그대로 들어 있는 파일이 있는지 검색한다(값을 화면이나 파일에 출력하지 않는다. 일치한 파일 수만 센다). 한 건이라도 있으면 커밋하지 말고 failed 로 보고한다.
4. 다음 경로를 지정해서 스테이지한다: .gitignore, .claude/settings.json, .claude/hooks, .claude/skills, skills-lock.json, docs/lead.
5. git status --short 로 스테이지된 목록을 확인한다. 위 경로 밖의 파일이 스테이지되어 있으면 빼낸다. .claude/settings.local.json 이 있더라도 스테이지하지 않는다.
6. dev 에 커밋한다. 커밋 메시지 제목은 다음과 같이 한다: Pause point 2026-10-12: commit env, skills, hooks, rules and lead docs for cross-PC work
7. 완료 기준의 명령을 실행하고 실제 출력을 결과 파일에 적는다.

제약:
- .claude/ 와 docs/lead/ 와 CLAUDE.md, AGENTS.md, opencode.json 의 내용을 고치지 않는다. 줄바꿈 변환 경고는 무시해도 된다.
- git add -A 와 git add . 은 쓰지 않는다.
- main 에 커밋하거나 머지하지 않는다. git push 하지 않는다(원격이 없다).
- 제품 코드(pyproject.toml, uv.lock, src/, tests/)는 건드리지 않는다.
- 이 작업 중에 docs/lead/ 아래 파일이 추가로 바뀌지는 않는다. 커밋 뒤에도 수정된 파일이 남아 있으면 그 목록을 결과 파일에 적고 다시 커밋하지는 않는다.

소유 범위: .gitignore 의 두 줄 삭제, 위 경로들의 스테이지와 dev 커밋 하나, 결과 파일.

완료 기준:
1. git log --oneline -3 dev 의 맨 위가 이번 커밋이다. 해시를 결과 파일에 적는다.
2. git status --short 의 출력이 비어 있다.
3. git ls-files .claude skills-lock.json 의 출력에 .claude/settings.json, .claude/hooks/guard-check.mjs, .claude/hooks/lead-edit-guard.mjs, .claude/hooks/lead-inbox-gate.mjs, .claude/skills/orca-cli/SKILL.md, .claude/skills/orchestration/SKILL.md, skills-lock.json 이 모두 있다.
4. git ls-files docs/lead 의 출력에 HANDOVER_2026-10-12.md, WORKLOG_2026-10-12.md, WORK_RECORD_2026-10-12.md, reference/DESIGN_BRIEF.md, reference/reports/T-0-skeleton.md 가 있다.
5. git ls-files 의 출력에 runs/, .venv/, .orca-pod/, .omo/ 로 시작하는 경로가 없다.
6. git show --stat HEAD 의 출력을 결과 파일에 적는다.
7. 3번의 비밀값 검색에서 일치한 파일 수가 0 이다.

결과 파일: .orca-pod/reports/T-0b-final-commit.md
  결과와 증거를 전부 이 파일에 쓴다. 완료 보고에는 세 문장 요약과 --report-path .orca-pod/reports/T-0b-final-commit.md 만 넣는다.

할 수 없을 때: 조건을 바꾸지 말고, 무엇이 왜 안 되는지와 대안을 결과 파일에 적고 --outcome failed 로 보고한다.
