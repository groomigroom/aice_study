파이썬에서 quantile()은 데이터를 크기순으로 나열했을 때 지정한 비율(분위수)에 해당하는 값을 구하는 함수·메서드예요. 주로 Pandas(Series/DataFrame)나 NumPy에서 데이터 분포를 파악할 때 씁니다. [1] (https://wikidocs.net/155537), [2] (https://blog.eunsukim.me/posts/understanding-quantile-quartile-and-percentile), [3] (https://www.youtube.com/watch?v=ISTkD1rXH6E), [4] (https://freeworldhanne10.tistory.com/39)

핵심 의미

• q에 0과 1 사이의 소수(예: 0.25, 0.5, 0.75)를 넣어 그 비율 지점의 값을 계산합니다. [1] (https://labex.io/ko/tutorials/pandas-dataframe-quantile-method-68703), [2] (https://wikidocs.net/155537), [3] (https://freeworldhanne10.tistory.com/39)
• 대표적인 기준:
        • 0.0: 최솟값
        • 0.25: 제1사분위수(Q1, 하위 25% 지점)
        • 0.5: 제2사분위수(Q2, 중앙값·기본값)
        • 0.75: 제3사분위수(Q3, 상위 25% 경계·하위 75% 지점)
        • 1.0: 최댓값 [1] (https://star7sss.tistory.com/1052), [2] (https://seong6496.tistory.com/357), [3] (https://blog.eunsukim.me/posts/understanding-quantile-quartile-and-percentile), [4] (https://wikidocs.net/155537)

사용 예시

python
import numpy as np
import pandas as pd

s = pd.Series([10, 20, 30, 40, 50])
print(s.quantile(0.5))            # 30.0 (중앙값)
print(s.quantile([0.25, 0.75]))  # 0.25 -> 20.0, 0.75 -> 40.0

arr = np.array([10, 20, 30, 40, 50])
print(np.quantile(arr, 0.5))     # 30.0
코드를 사용할 때는 주의가 필요합니다.

주요 옵션과 유의점

• Pandas DataFrame.quantile(): q(기본 0.5), axis(기본 0 열 방향, 1 행 방향), numeric_only, interpolation(지점 사이에 값이 떨어질 때 보간법: linear, lower, higher, midpoint, nearest)을 지정할 수 있습니다. 자세한 예시는 위키독스 Pandas DataFrame 분위수 정리에서 확인할 수 있어요.
• 비슷한 함수와의 차이: np.percentile()은 q를 0~100 백분율로 받고, quantile()은 0~1 비율로 받는 차이가 흔합니다.
• 용어 관계: quantile(분위수)은 전체 포괄 개념이고, 4등분한 것이 quartile(사분위수), 100등분 기준이 percentile(백분위수)입니다. [1] (https://m.blog.naver.com/wideeyed/221609442389), [2] (https://wikidocs.net/155537), [3] (https://blog.eunsukim.me/posts/understanding-quantile-quartile-and-percentile), [4] (https://star7sss.tistory.com/1052), [5] (https://www.youtube.com/watch?v=6bmRmeSEiUo&t=1), [6] (https://cosmosproject.tistory.com/828), [7] (https://seong6496.tistory.com/357)
