```python
#선형 회귀 라이브러리 불러오기
from sklearn.linear_model import LinearRegression
```
```python
#선형 회귀 생성하기
reg = LinearRegression()
```
------------
# fit()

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

------------------

# coef_, intercept_

파이썬 scikit-learn의 LinearRegression()에서 coef_는 직선의 기울기(가중치)를, intercept_는 y절편(편향)을 의미합니다.
선형 회귀는 데이터를 가장 잘 설명하는 직선 식(\(y = wx + b\))을 찾는 모델인데, 여기서 학습된 결과값이 바로 이 두 속성에 저장됩니다.

1. 기울기 (coef_)

• 수학적 의미: \(y = wx + b\) 식에서 \(w\) (가중치, Weight)에 해당합니다.
• 데이터 해석: 입력값(\(x\))이 1만큼 증가할 때, 예측값(\(y\))이 얼마나 변하는지를 나타냅니다.
	• 예: coef_가 3.5라면, 공부 시간(\(x\))이 1시간 늘어날 때마다 시험 점수(\(y\))가 3.5점 오른다는 뜻입니다.
	• 값이 양수(+)면 비례 관계, 음수(-)면 반비례 관계를 가집니다.
	• 절댓값이 클수록 해당 특성(\(x\))이 결과(\(y\))에 미치는 영향력이 큽니다.
• 특징: 독립변수(특성, Feature)가 여러 개일 수 있으므로 항상 배열(array) 형태로 반환됩니다.

2. 절편 (intercept_)

• 수학적 의미: \(y = wx + b\) 식에서 \(b\) (편향, Bias)에 해당합니다.
• 데이터 해석: 모든 입력값(\(x\))이 0일 때의 기본 예측값(\(y\))을 나타냅니다.
	• 예: intercept_가 50이라면, 공부 시간(\(x\))이 0시간일 때 기본적으로 받을 수 있는 점수(\(y\))가 50점이라는 뜻입니다.
• 특징: 그래프에서 직선이 \(y\)축과 만나는 지점의 위치(높낮이)를 결정합니다. (주의: 코드로 호출할 때는 뒤에 언더바를 붙여 model.intercept_로 작성해야 합니다.)

3. 코드 예시로 한눈에 보기

python
from sklearn.linear_model import LinearRegression
import numpy as np

# X: 공부 시간, y: 시험 점수
X = np.array([[1], [2], [3], [4]])
y = np.array([55, 60, 65, 70])

model = LinearRegression()
model.fit(X, y)

print("기울기 (coef_):", model.coef_)         # 출력: [5.]
print("절편 (intercept_):", model.intercept_) # 출력: 50.0
코드를 사용할 때는 주의가 필요합니다.
• 도출된 공식: \(\text{점수} = 5 \times \text{공부시간} + 50\)
• 해석: 기본 점수는 50점(intercept_)이고, 1시간 공부할 때마다 점수가 5점(coef_)씩 오릅니다.
혹시 지금 다중 선형 회귀(특성이 여러 개인 경우)의 coef_ 해석이나, 학습된 모델로 실제 예측(predict)을 수행하는 방법에 대해서도 더 알아보고 싶으신가요?
