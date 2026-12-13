파이썬 pandas에서 dropna()는 결측값(NaN, None 등)이 있는 행(기본값 axis=0)을 지우는 메서드이고, dropna(how='all')은 행의 모든 값이 결측값일 때만 그 행을 지웁니다. [1] (https://wikidocs.net/153202), [2] (https://www.youtube.com/watch?v=mAzJfIFiiN0), [3] (https://velog.io/@akqkzk0022/28%EC%9D%BC%EC%B0%A8DataFrame%EA%B8%B0%EC%B4%88-%EA%B2%B0%EC%B8%A1%EC%B9%98-%EC%A0%9C%EC%96%B4dropna)

핵심 차이

• df.dropna() (how='any'가 기본값): 해당 행에 결측값이 하나라도 있으면 삭제합니다.
• df.dropna(how='all'): 해당 행의 모든 열이 결측값일 때만 삭제합니다. 일부 값이라도 살아 있으면 행을 남깁니다. [1] (https://investraveler.tistory.com/120), [2] (https://hungryap.tistory.com/67), [3] (https://www.youtube.com/watch?v=mAzJfIFiiN0), [4] (https://velog.io/@akqkzk0022/28%EC%9D%BC%EC%B0%A8DataFrame%EA%B8%B0%EC%B4%88-%EA%B2%B0%EC%B8%A1%EC%B9%98-%EC%A0%9C%EC%96%B4dropna)

간단한 예시

python
import pandas as pd
import numpy as np

df = pd.DataFrame({
    "A": [1.0, 2.0, np.nan],
    "B": [np.nan, 5.0, np.nan],
})

df.dropna()            # 0번, 2번 행 삭제 -> 1번 행([2.0, 5.0])만 남음
df.dropna(how="all")   # 2번 행([nan, nan])만 삭제 -> 0번, 1번 행 남음
코드를 사용할 때는 주의가 필요합니다.

자주 쓰는 옵션

• axis=1: 행 대신 결측값이 있는 열을 기준으로 제거합니다. (예: df.dropna(axis=1, how='all')은 전부 비어 있는 열만 제거)
• subset=[...]: 지정한 일부 열만 기준으로 결측치를 검사합니다.
• inplace=True: 새 DataFrame을 반환하지 않고 원본 df를 직접 수정합니다. [1] (https://simon-yoon.tistory.com/59), [2] (https://wikidocs.net/153202), [3] (https://cosmosproject.tistory.com/308), [4] (https://www.youtube.com/watch?v=mAzJfIFiiN0), [5] (https://hungryap.tistory.com/67)
원하시는 방향에 맞춰 더 자세히 도와드릴 수 있어요:
실제 데이터 예시나 코드 적용 방법thresh·subset 등 다른 옵션 활용법결측치 채우기(fillna)와의 비교
어떤 부분이 가장 궁금하신가요?
