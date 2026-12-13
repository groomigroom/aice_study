파이썬에서 IQR(Interquartile Range, 사분위수 범위)은 데이터의 중간 50%가 얼마나 퍼져 있는지를 나타내는 통계 지표로, Q3(75% 지점) - Q1(25% 지점)으로 계산하며 주로 상자그림(boxplot) 기준과 이상치(outlier) 탐지에 쓰입니다. [1] (https://fhaktj8-18.tistory.com/entry/%ED%8C%90%EB%8B%A4%EC%8A%A4-pandas-IQR-%ED%99%9C%EC%9A%A9%ED%95%B4%EC%84%9C-%EC%9D%B4%EC%83%81%EC%A0%90outlier-%EC%B0%BE%EA%B3%A0-%EC%82%AD%EC%A0%9C%ED%95%98%EA%B8%B0), [2] (https://phsun102.tistory.com/187), [3] (https://www.youtube.com/watch?v=nUm6cSjE5Y4&t=18), [4] (https://jeepedia.com/it-bigdata/%ED%8C%8C%EC%9D%B4%EC%8D%AC-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%9D%B4%EC%83%81%EC%B9%98-%EC%B0%BE%EA%B8%B0-iqr-%ED%99%95%EC%9D%B8)

핵심 개념

• Q1 (제1사분위수): 데이터를 오름차순 정렬했을 때 하위 25%에 해당하는 값
• Q3 (제3사분위수): 상위 25%(누적 75%)에 해당하는 값
• IQR: Q3 - Q1 (극단값에 덜 민감함) [1] (https://aliencoder.tistory.com/36), [2] (https://namu.wiki/w/IQR), [3] (https://www.youtube.com/watch?v=oI8P0XgMrQI&t=34), [4] (https://phsun102.tistory.com/187), [5] (https://www.youtube.com/watch?v=nUm6cSjE5Y4&t=18)

파이썬 사용 예시

pandas에서 분위수를 구해 직접 빼는 방식이 가장 흔합니다. [1] (https://aliencoder.tistory.com/36), [2] (https://www.youtube.com/watch?v=nUm6cSjE5Y4&t=18)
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

자주 쓰이는 곳

• 이상치 필터링: Q1 - 1.5 * IQR 미만 또는 Q3 + 1.5 * IQR 초과 값을 후보로 잡습니다.
• 상자그림(Box plot): 네모 상자 높이/폭이 IQR이고, 수염(whisker)도 통상 1.5 * IQR 규칙을 따릅니다. [1] (https://www.youtube.com/watch?v=XuoMdeTqteM), [2] (https://shareknowledge-top.tistory.com/entry/%EB%B9%85%EB%B6%84%EA%B8%B0-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%9D%B4%EC%83%81%EC%B9%98-%EC%B0%BE%EA%B8%B0-IQR-%ED%99%95%EC%9D%B8), [3] (https://datashin.inblog.io/%EB%8D%B0%EC%9D%B4%ED%84%B0-%EB%B6%84%EC%84%9D-%ED%95%B5%EC%8B%AC-%EC%82%AC%EB%B6%84%EC%9C%84%EC%88%98-%EC%99%84%EB%B2%BD-%EA%B0%80%EC%9D%B4%EB%93%9C-python-%EC%BD%94%EB%93%9C-%EC%83%81%EC%9E%90-%EA%B7%B8%EB%A6%BC-46368), [4] (https://fhaktj8-18.tistory.com/entry/%ED%8C%90%EB%8B%A4%EC%8A%A4-pandas-IQR-%ED%99%9C%EC%9A%A9%ED%95%B4%EC%84%9C-%EC%9D%B4%EC%83%81%EC%A0%90outlier-%EC%B0%BE%EA%B3%A0-%EC%82%AD%EC%A0%9C%ED%95%98%EA%B8%B0)
실습 코드나 이상치 제거 외에 클리핑(대체) 같은 처리법이 궁금하면 이어서 알려드릴게요. [1] (https://wikidocs.net/291407), [2] (https://fhaktj8-18.tistory.com/entry/%ED%8C%90%EB%8B%A4%EC%8A%A4-pandas-IQR-%ED%99%9C%EC%9A%A9%ED%95%B4%EC%84%9C-%EC%9D%B4%EC%83%81%EC%A0%90outlier-%EC%B0%BE%EA%B3%A0-%EC%82%AD%EC%A0%9C%ED%95%98%EA%B8%B0)
