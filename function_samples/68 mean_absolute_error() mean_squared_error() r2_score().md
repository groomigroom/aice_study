```python
import numpy as np
from sklearn.ensemble import RandomForestRegressor
# 1. 평가 지표 함수 불러오기 (RMSE 전용 함수 포함)
from sklearn.metrics import mean_absolute_error, mean_squared_error, root_mean_squared_error, r2_score

# 2. 모델 학습 및 예측 (예시: 랜덤포레스트 회귀)
model = RandomForestRegressor(random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_valid)  # 예측값 생성

# 3. 회귀 모델 성능 평가 (y_true=y_valid, y_pred=y_pred 순서 고정)
mae = mean_absolute_error(y_valid, y_pred)
mse = mean_squared_error(y_valid, y_pred)
rmse = root_mean_squared_error(y_valid, y_pred) # squared=False 대신 사용!
# 또는 rmse = np.sqrt(mse) 로 계산해도 동일합니다.
r2 = r2_score(y_valid, y_pred)

print(f"MAE  : {mae:.4f}")
print(f"MSE  : {mse:.4f}")
print(f"RMSE : {rmse:.4f}")
print(f"R2   : {r2:.4f}")

```
