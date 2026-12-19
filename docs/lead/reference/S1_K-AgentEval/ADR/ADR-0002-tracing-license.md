# ADR-0002 — 추적 도구는 Langfuse(MIT) 또는 Opik(Apache-2.0), Arize Phoenix는 쓰지 않는다

| 항목 | 내용 |
|---|---|
| 문서명 | ADR-0002 |
| 프로젝트 | S1 K-AgentEval |
| 상태 | 초안 v0.1 (2026-10-05) — 제안됨 |
| 관련 문서 | `../ARCHITECTURE.md` §3·§5 |

## 맥락

채점 호출·비용·근거를 추적할 셀프호스트 도구가 필요하다. 오픈소스 라이선스 선택 근거를 문서로 설명할 수 있어야 한다.

## 결정

Langfuse(MIT) 또는 Opik(Apache-2.0)을 쓴다. 착수 시 둘 중 하나로 확정한다.

| 도구 | 라이선스 (리서치) | 근거 (등급) |
|---|---|---|
| Langfuse | MIT. v4.47.0, Python SDK 4.15.6 *"OpenTelemetry-based (v4 rewrite, March 2026)"* | 리서치 기록 (C) |
| Opik | *"Apache-2.0 licensed, free to self-host the full platform (server + web app + SDKs)"* | 리서치 기록 (C) |
| Arize Phoenix (기각) | *"Elastic License 2.0 (ELv2) — source-available, NOT OSI-approved open source. Restriction clause prohibits offering the software as a hosted/managed service…"* | 리서치 기록 (C) |

관측 서비스도 OpenTelemetry 기반이므로, Langfuse를 고르면 연동 단계에서 같은 계열 도구를 쓸 수 있다 (추론).

## 결과

- ELv2는 조직 내부 사용은 허용되지만 OSI 승인 오픈소스가 아니어서 법무 검토 대상이 된다 — 선택 이유를 문서로 설명할 수 있음.
- 연동 단계에서 OTLP 엔드포인트만 공용 수집기로 바꾸면 된다.

> ⏸ 보류(웹 리서치 필요): 착수 시점 버전과 셀프호스트 요구 자원 (README H-08).
