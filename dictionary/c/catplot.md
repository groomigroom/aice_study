```python
import seaborn as sns
sns.catplot(y='airline', x='price', col='class', data=df)
```
# categorical plot
```
범주형 산점도이다.
범주형 데이터와 수치형 데이터의 관계를 시각화할 수 있는 그래프입니다.
```
-------------
# 범주형 데이터와 수치형 데이터
범주형 데이터는 대상을 특정 그룹이나 항목으로 나누는 데이터이고, 수치형 데이터는 크기나 양을 숫자로 측정해 계산이 가능한 데이터예요. [1] (https://m.blog.naver.com/cslee_official/222207347506), [2] (https://thebook.io/080217/0139/), [3] (https://bekoinny.tistory.com/69)

1. 범주형 데이터 (Categorical / 질적 데이터)

관측 결과를 여러 범주나 항목으로 구분한 값으로, 사칙연산(더하기·빼기 등)을 해도 크기나 양의 의미가 생기지 않아요. [1] (https://wikidocs.net/223568), [2] (https://leedakyeong.tistory.com/entry/%EC%88%98%EC%B9%98%ED%98%95-%EC%9E%90%EB%A3%8Cnumerical-data%EC%99%80-%EB%B2%94%EC%A3%BC%ED%98%95-%EC%9E%90%EB%A3%8Ccategorical-data), [3] (https://m.blog.naver.com/cslee_official/222207347506)
• 명목형(Nominal): 범주 간에 순서나 우위가 없는 데이터예요.
	• 예시: 혈액형(A, B, O, AB), 성별, 지역, MBTI [1] (https://wikidocs.net/216451), [2] (https://velog.io/@ili0820/%EB%B2%94%EC%A3%BC%ED%98%95-%EC%9E%90%EB%A3%8CCategorical-dataQualitative-data), [3] (https://m.blog.naver.com/cslee_official/222207347506), [4] (https://leedakyeong.tistory.com/entry/%EC%88%98%EC%B9%98%ED%98%95-%EC%9E%90%EB%A3%8Cnumerical-data%EC%99%80-%EB%B2%94%EC%A3%BC%ED%98%95-%EC%9E%90%EB%A3%8Ccategorical-data)
• 순서형(Ordinal): 범주 사이에 순서나 등급은 있지만, 간격이 일정하다고 단정하기 어려운 데이터예요.
	• 예시: 학점(A+, A, B), 만족도(매우 만족·만족·불만족), 경기 메달 순위 [1] (https://m.blog.naver.com/cslee_official/222207347506), [2] (https://wikidocs.net/223568), [3] (https://wikidocs.net/216451), [4] (https://leedakyeong.tistory.com/entry/%EC%88%98%EC%B9%98%ED%98%95-%EC%9E%90%EB%A3%8Cnumerical-data%EC%99%80-%EB%B2%94%EC%A3%BC%ED%98%95-%EC%9E%90%EB%A3%8Ccategorical-data)

2. 수치형 데이터 (Numerical / 양적 데이터)

숫자 형태로 측정되며, 평균이나 합계 같은 수학적 계산이 의미 있는 데이터예요. [1] (https://m.blog.naver.com/cslee_official/222207347506), [2] (https://leedakyeong.tistory.com/entry/%EC%88%98%EC%B9%98%ED%98%95-%EC%9E%90%EB%A3%8Cnumerical-data%EC%99%80-%EB%B2%94%EC%A3%BC%ED%98%95-%EC%9E%90%EB%A3%8Ccategorical-data), [3] (https://bekoinny.tistory.com/69)
• 이산형(Discrete): 셀 수 있는 정수 단위로 떨어지는 데이터예요.
	• 예시: 방문객 수, 판매 개수, 사고 건수 [1] (https://m.blog.naver.com/cslee_official/222207347506), [2] (https://leedakyeong.tistory.com/entry/%EC%88%98%EC%B9%98%ED%98%95-%EC%9E%90%EB%A3%8Cnumerical-data%EC%99%80-%EB%B2%94%EC%A3%BC%ED%98%95-%EC%9E%90%EB%A3%8Ccategorical-data)
• 연속형(Continuous): 측정 단위를 더 잘게 쪼갤 수 있어 값이 끊어지지 않고 이어지는 데이터예요.
	• 예시: 키, 몸무게, 온도, 시간 [1] (https://m.blog.naver.com/cslee_official/222207347506), [2] (https://leedakyeong.tistory.com/entry/%EC%88%98%EC%B9%98%ED%98%95-%EC%9E%90%EB%A3%8Cnumerical-data%EC%99%80-%EB%B2%94%EC%A3%BC%ED%98%95-%EC%9E%90%EB%A3%8Ccategorical-data)

3. 활용과 분석 차이

• 범주형 데이터: 빈도수나 비율을 세고, 막대그래프나 최빈값으로 요약하기 좋아요. 머신러닝에서는 인코딩(원-핫 인코딩, 라벨 매핑 등)을 거쳐 다루는 경우가 많아요.
• 수치형 데이터: 평균, 표준편차, 상관관계 등을 계산하고, 히스토그램이나 산점도로 분포와 관계를 보기 좋아요.
• 참고: 같은 정보라도 어떻게 측정하느냐에 따라 달라질 수 있어요. 예를 들어 '나이(24세)'는 수치형이지만, '20대'처럼 구간으로 묶으면 범주형으로 바뀝니다. [1] (https://metricgate.com/blogs/ko/categorical-vs-numerical-data-types/), [2] (https://www.youtube.com/watch?v=u0B5qhsoMzg), [3] (https://velog.io/@ili0820/%EB%B2%94%EC%A3%BC%ED%98%95-%EC%9E%90%EB%A3%8CCategorical-dataQualitative-data), [4] (https://www.reddit.com/r/explainlikeimfive/comments/1cjaj3h/eli5_difference_between_categorical_and/?tl=ko), [5] (https://soy3on.tistory.com/142)
어떤 맥락에서 이 개념을 보고 계신지 알려주시면 설명을 더 맞춰드릴 수 있어요:
• 통계·데이터 분석 또는 머신러닝 전처리 중 어디에 쓰는지
• 헷갈리는 구체적인 예시 데이터가 있는지
