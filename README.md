# lit-feed

LFP 고상합성, LFP ICP 분석, 반도체 패키징 소재(PID / epoxy / glass core) 원소분석 관련 핵심 문헌과 주간 신규 문헌 데이터입니다.

## 파일

- `feed.json`: 앱이 읽는 데이터 (Raw URL: `https://raw.githubusercontent.com/seastar1-create/lit-feed/main/feed.json`)
- `feed.md`: 사람이 읽는 버전. `python3 scripts/render_md.py`로 `feed.json`에서 생성합니다.

## feed.json 구조 (schema_version 1)

- `updated`: 마지막 갱신일 (YYYY-MM-DD)
- `sections[]`: `id`, `name`
- `items[]`:
  - `id`: 고유 ID. baseline은 `b-…`, 주간 추가분은 `w-YYYYMMDD-N`
  - `added`: 추가된 날짜
  - `source`: `baseline` 또는 `weekly`
  - `role`: `core` 또는 `supplementary`
  - `section`: `lfp-synthesis` | `lfp-icp` | `packaging`
  - `tag`: `PID` | `epoxy` | `glass core` | `null`
  - `title`, `authors`, `venue`, `year`, `doi`, `url`
  - `summary`: 핵심 내용 (한국어, 영어 용어 병기)
  - `implication`: 분석 실무 시사점

## 갱신 규칙

- 주간 업데이트는 `items`에 새 항목을 추가만 하고, 기존 항목은 고치지 않습니다.
- 추가 후 `updated`를 바꾸고 `feed.md`를 다시 생성해 커밋합니다.
- 실제로 확인한 문헌만 넣고, 제목·저자·DOI는 지어내지 않습니다.
