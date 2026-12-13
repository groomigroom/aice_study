```
파이썬에서 IQR(Interquartile Range, 사분위수 범위)은
데이터의 중간 50%가 얼마나 퍼져 있는지를 나타내는 통계 지표로,
Q3(75% 지점) - Q1(25% 지점)으로 계산하며 주로 상자그림(boxplot)
기준과 이상치(outlier) 탐지에 쓰입니다.
```
# 핵심 개념

• Q1 (제1사분위수): 데이터를 오름차순 정렬했을 때 하위 25%에 해당하는 값
• Q3 (제3사분위수): 상위 25%(누적 75%)에 해당하는 값
• IQR: Q3 - Q1 (극단값에 덜 민감함) 

# 파이썬 사용 예시

pandas에서 분위수를 구해 직접 빼는 방식이 가장 흔합니다.

python
import pandas as pd

s = pd.Series([10, 12, 13, 14, 15, 16, 18, 100])

q1 = s.quantile(0.25)
q3 = s.quantile(0.75)
iqr = q3 - q1

lower = q1 - 1.5 * iqr
upper = q3 + 1.5 * iqr

outliers = s[(s < lower) | (s > upper)]
코드를 사용할 때는 주의가 필요합니다.

# 자주 쓰이는 곳

• 이상치 필터링: Q1 - 1.5 * IQR 미만 또는 Q3 + 1.5 * IQR 초과 값을 후보로 잡습니다.
• 상자그림(Box plot): 네모 상자 높이/폭이 IQR이고, 수염(whisker)도 통상 1.5 * IQR 규칙을 따릅니다.
