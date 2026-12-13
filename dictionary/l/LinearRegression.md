```python
#선형 회귀 라이브러리 불러오기
from sklearn.linear_model import LinearRegression
```
```python
#선형 회귀 생성하기
reg = LinearRegression()
```
------------
```
파이썬(사이킷런, scikit-learn)에서 LinearRegression()의 fit()
메서드는 입력 데이터(X)와 정답 데이터(y)를 바탕으로 선형 회귀 모델을 학습시키는 함수입니다.
```

쉽게 말해 주어진 데이터에 가장 잘 맞는 직선(또는 초평면) 방정식 $\(\hat{y} = wx + b\)$을
찾기 위해 기울기(가중치, coef_)와 절편(편향, intercept_)을 계산해 모델 안에 저장하는 과정입니다.

# fit()이 하는 일

* 데이터 학습: 독립변수 X와 종속변수 y를 받아 두 변수 사이의 관계를 계산합니다.
* 파라미터 저장: 학습이 끝나면 구해진 기울기(가중치)는 model.coef_, y절편은 model.intercept_ 속성에 저장됩니다.
* 예측 준비 완료: fit()을 마친 모델은 이후 model.predict()로 새로운 입력값에 대한 예측값을 낼 수 있습니다. 

# 기본 사용 예시

```python
from sklearn.linear_model import LinearRegression

# 1. 독립변수 X (보통 2차원 형태)와 종속변수 y 준비
X = [[1], [2], [3], [4]]
y = [3, 5, 7, 9]

# 2. 모델 생성 및 학습(fit)
model = LinearRegression()
model.fit(X, y)

# 3. 학습된 기울기, 절편 확인 및 예측
print("기울기:", model.coef_)       # [2.]
print("절편:", model.intercept_)    # 1.0
print("예측:", model.predict([[5]])) # [11.]
```
