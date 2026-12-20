```python
import xgboost as xgb
from xgboost import XGBRegressor
from sklearn.metrics import mean_squared_error, r2_score
import numpy as np

# 1. 모델 생성 (질문하신 4가지 주요 파라미터 적용)
model_xgb = XGBRegressor(
    n_estimators=100,      # 부스팅 반복 횟수 (생성할 트리 개수)
    learning_rate=0.1,     # 학습률 (각 트리의 기여도 조절)
    max_depth=5,           # 트리 최대 깊이 (과적합 제어)
    random_state=42        # 결과 재현을 위한 시드 고정
)

# 2. 모델 학습 (전처리 및 스케일링이 완료된 학습 데이터 사용)
model_xgb.fit(X_train, y_train)

# 3. 검증 데이터 예측
y_pred = model_xgb.predict(X_val)

# 4. 성능 평가 (회귀 문제 대표 지표: RMSE, R2)
rmse = np.sqrt(mean_squared_error(y_val, y_pred))
r2 = r2_score(y_val, y_pred)

print(f"RMSE: {rmse:.4f}")
print(f"R2 Score: {r2:.4f}")
```
