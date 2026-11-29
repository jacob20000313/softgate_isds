# OpenML-50 사후 진단

- 성공 run: 2500
- 실패 run: 0
- 누락/실패 seed: 0
- SiLU 대비 -1%p 이하 사례: 88
- seed 표준편차 2%p 이상 사례: 125
- gate 이동 정체 사례: 217
- validation→test -3%p 이하 사례: 491

## 결과가 나쁠 때 원인 판정 순서

1. `coverage_gaps.csv`: 누락을 성능 0으로 처리하지 않는다.
2. `hpo_audit.csv`: trial 수, test 미사용, rerank seed 분산을 확인한다.
3. `high_seed_variance_cases.csv`: 최적화 불안정과 seed 의존성을 확인한다.
4. `gate_stuck_cases.csv`: gate LR 부족, 대칭 초기화, gradient 정체를 의심한다.
5. `validation_test_gap_cases.csv`: split 과적합과 작은 데이터 분산을 의심한다.
6. `training_diagnostics.csv`의 최소 class recall: 불균형 데이터 실패를 확인한다.
7. `overlapping_group_results.csv`: 고차원·다중클래스·불균형이 겹친 조건을 본다.
8. primary 결과를 본 뒤에만 fixed/random gate, gate LR {0.01,0.1,1}, sharing ablation을 별도 표로 실행한다.

통계 단위는 seed가 아니라 dataset이다. dataset별 seed 평균 후 Friedman과 paired Wilcoxon-Holm을 계산한다.
