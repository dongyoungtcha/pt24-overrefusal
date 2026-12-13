# Refused but Benign

LLM 과잉 거절 이후의 사용자 행동을 측정하기 위한 연구계획 및 분석 코드입니다. 3가지 거절 전략과 2개 도메인의 반복측정 설계이며 참가자당 6회 시행합니다. 모집 목표 40명, 분석 목표 36명은 잠정 수치입니다. 실제 참가자 데이터 수집, 윤리 승인, 최종 자극물 검증은 아직 완료되지 않았습니다.

## 실행 방법 (프로젝트 최상위 폴더)

```bash
python -m pip install -r requirements.txt
python analysis/analyze.py --data test/smoke_fixture_NOT_REAL_DATA.csv --out smoke_results.md
python analysis/power.py --design within3x6 --n 36 --reps 12 --out power_smoke.csv
python paper/make_power.py --input power_smoke.csv --out power_smoke.pdf
```

위 결과는 소프트웨어 테스트용이며 실제 참가자 연구 결과가 아닙니다. 조건만 포함한 검정력 비교는 `python analysis/power.py --reps 500 --out power_results.csv`로 실행할 수 있습니다. 실패한 적합은 비기각으로 계산하며 실패 횟수를 별도로 기록합니다. 최종 분석 모형의 검정력 및 대안 가정 검증은 남아 있습니다. 기존 논문의 그래프는 재현되지 않은 예비 수치임을 명시하여 유지했습니다.

실제 분석은 비식별화 및 코딩 완료 데이터를 `data/responses.csv`에 저장한 뒤 `python analysis/analyze.py --out results.md`로 실행합니다. 참가자 단위 부트스트랩, 전략과 도메인의 상호작용, 행동 구성요소, 중단 및 민감도 분석을 포함합니다. 연구 목적 인지 여부는 수기 코딩이 필요합니다. 추정 불가능한 모형은 결과를 출력하지 않습니다.

`instruments/`는 초안이며, `python collection/collect_refusals.py --dry-run`은 실제 API를 호출하지 않는 테스트입니다. 실제 자극물 선정은 사람의 판정 및 독립적인 무해성 검토 이후 진행합니다. 실제 응답이나 API 키를 공개 저장소에 올리지 않습니다.

논문은 `paper/`에 있으며, 해당 폴더에서 `pdflatex main.tex`를 두 번 실행하면 됩니다. 상세 사항은 영문 README와 데이터 스키마를 참고하십시오.
