```python
#결과 검증을 위해 MSE 라이브러리 불러오기
#최종적으로는 RMSE를 사용하기
from sklearn.metrics import mean_squared_error
#MSE 라이브러리에서 RMSE는 squared 옵션을 False로 설정하기
rmse = mean_squared_error(y_test, y_pred)
```

```
제시된 코드는 실제값(y_test)과 예측값(y_pred)의 평균 제곱 오차(MSE)를 계산하는 코드이며,
주석처럼 RMSE를 구하려면 squared=False 옵션이 빠졌거나 별도로 제곱근을 씌워야 합니다.
```

# 코드 한 줄씩 살펴보기

* from sklearn.metrics import mean_squared_error: scikit-learn에서 회귀 모델 평가용 MSE 함수를 불러옵니다.
* rmse = mean_squared_error(y_test, y_pred): 테스트 데이터의 실제값(y_test)과 모델이 예측한 값(y_pred)의 오차를 제곱해 평균 낸 MSE 값을 구해 rmse 변수에 저장합니다.


# RMSE로 계산하려면?

현재 코드 그대로 실행하면 제곱근이 빠진 MSE가 들어갑니다. RMSE는 오차를 원래 단위와 맞춰 직관적으로 해석하기 위해 MSE에 제곱근을 씌운 값입니다.

* 구버전 scikit-learn(1.x대)에서 squared=False를 쓰던 방식:
```python
rmse = mean_squared_error(y_test, y_pred, squared=False)
```
(참고: 최신 scikit-learn에서는 squared 인자가 deprecated/제거되고 root_mean_squared_error 함수가 추가되었으니, 사용하는 scikit-learn 버전에 맞게 확인하세요.)
* 버전 상관없이 확실하게 구하는 방식:
```python
import numpy as np
from sklearn.metrics import mean_squared_error

mse = mean_squared_error(y_test, y_pred)
rmse = np.sqrt(mse)
```
