판다스의 pd.qcut()은 분위수(quantile)를 기준으로 연속형 데이터를 여러 구간으로 나누어 범주형으로 바꾸는 함수예요. 쉽게 말해 각 구간에 들어가는 데이터 개수가 최대한 비슷하도록 자르는 방식이에요. [1] (https://chonchony.tistory.com/entry/Python-Pandas-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EB%B6%84%ED%95%A0-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EA%B7%A0%EB%93%B1-%EB%B6%84%ED%95%A0-cut-qcut), [2] (https://kimpanda.tistory.com/147), [3] (https://sosoeasy.tistory.com/344), [4] (https://everyday-joyful.tistory.com/entry/pandas-pdqcut-%EA%B3%BC-pdcrosstab)

핵심 특징

• 분위수 기준 분할(상대평가 느낌): q에 정수를 넣으면 그 개수만큼 균등한 비율의 분위수로 나누고, [0, 0.25, 0.75, 1]처럼 비율 리스트를 넣으면 원하는 백분위 구간대로 자를 수 있어요.
• 구간 너비는 다를 수 있음: 데이터 개수를 맞추기 때문에 값의 범위(구간 길이)는 구간마다 제각각일 수 있어요.
• pd.cut()과의 차이: pd.cut()은 값의 크기(구간 폭)를 기준으로 나누고, pd.qcut()은 데이터 개수(분위수)를 기준으로 나눠요. [1] (https://m.blog.naver.com/j7youngh/222849764342), [2] (https://www.youtube.com/watch?v=H9Vrmt7sigk&t=669), [3] (https://velog.io/@so_yeong/Pandas-%EA%B8%B0%EC%B4%88-%EA%B5%AC%EA%B0%84-%EB%82%98%EB%88%84%EA%B8%B0-cut%EA%B3%BC-qcut-%EC%B0%A8%EC%9D%B4%EC%99%80-%ED%99%9C%EC%9A%A9), [4] (https://kimpanda.tistory.com/147), [5] (https://sosoeasy.tistory.com/344)

기본 예시

python
import pandas as pd

s = pd.Series([10, 20, 30, 40, 50, 60])

# 3개 구간으로 나누기 (각 구간에 2개씩 배치)
pd.qcut(s, q=3)

# 구간 이름 지정하기
pd.qcut(s, q=3, labels=["하", "중", "상"])
코드를 사용할 때는 주의가 필요합니다.
qcut()과 cut()의 차이와 활용법에 대해 더 자세히 보고 싶다면 구간 나누기 | cut()과 qcut() 차이와 활용이나 데이터 균등 분할 (cut, qcut) 글도 참고해 보세요. [1] (https://chonchony.tistory.com/entry/Python-Pandas-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EB%B6%84%ED%95%A0-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EA%B7%A0%EB%93%B1-%EB%B6%84%ED%95%A0-cut-qcut), [2] (https://velog.io/@so_yeong/Pandas-%EA%B8%B0%EC%B4%88-%EA%B5%AC%EA%B0%84-%EB%82%98%EB%88%84%EA%B8%B0-cut%EA%B3%BC-qcut-%EC%B0%A8%EC%9D%B4%EC%99%80-%ED%99%9C%EC%9A%A9)
원하시는 데이터 형태나 나누고 싶은 기준을 알려주시면, 그에 맞춰 qcut()과 cut() 중 어떤 게 맞을지랑 바로 쓸 수 있는 예제 코드를 만들어 드릴게요.
