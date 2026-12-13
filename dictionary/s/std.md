```
파이썬에서 std()는 표준편차(Standard Deviation)를 계산하는 함수/메서드예요.
데이터가 평균을 중심으로 얼마나 퍼져 있는지 나타내며,
값이 작으면 고르게 모여 있고 크면 들쭉날쭉하다는 뜻이에요.

순수 파이썬 내장 함수는 아니고, 주로 NumPy나 pandas에서 씁니다.
```
# 주요 사용법

* NumPy (np.std): 배열의 표준편차를 구합니다.
python
import numpy as np

arr = np.array([10, 20, 30, 40, 50])
np.std(arr)  # 기본 ddof=0 (모표준편차 기준)

- **pandas (`Series.std()`, `DataFrame.std()`)**: 열/행 단위로 표준편차를 계산합니다 [0.6.2, 0.6.3].
  ```python
  import pandas as pd

  s = pd.Series([2, 4, 4, 4, 5, 5, 7, 9])
  s.std()  # 기본 ddof=1 (표본표준편차 기준) [0.6.2, 0.6.3]

# 꼭 알아둘 옵션 (ddof, axis)

* ddof (자유도 보정값): 분모를 N - ddof로 계산합니다.
  * pandas 기본값 ddof=1: 표본표준편차
  * NumPy 기본값 ddof=0: 모표준편차
  * 두 라이브러리 결과를 맞추려면 ddof 값을 통일해야 합니다.
* axis (pandas/NumPy): 계산 방향을 정합니다. pandas DataFrame 기준 axis=0은 열별, axis=1은 행별 계산입니다.
