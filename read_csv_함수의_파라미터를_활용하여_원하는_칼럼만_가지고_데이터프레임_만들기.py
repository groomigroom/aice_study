import pandas as pd
import numpy as np

flight2 = pd.read_csv('Clean_Dataset.csv', index_col='stops', usecols=['stops', 'departure_time', 'arrival_time', 'destination_city'])
flight2

----------------------
#crosstab 확인하기
#crosstab은 판다스 라이브러리에서 범주형 데이터 2개를 비교 분석시에 사용함.
pd.crosstab(index=flight2.destination_city, columns=flight2.arrival_time)
