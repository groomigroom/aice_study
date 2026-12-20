```python
from xgboost import XGBClassifier
from sklearn.metrics import accuracy_score

# 1. 모델 생성 및 하이퍼파라미터 설정
xgb_model = XGBClassifier(
    n_estimators=100,    # 부스팅 반복 횟수 (생성할 트리 개수)
    learning_rate=0.1,   # 학습률 (각 트리의 기여도 조절)
    max_depth=5,         # 트리 최대 깊이 (과적합 방지)
    random_state=42      # 결과 재현을 위한 랜덤 시드 고정
)

# 2. 모델 학습 (X_train: 학습 데이터, y_train: 학습 정답)
xgb_model.fit(X_train, y_train)

# 3. 예측 수행 (X_valid 또는 X_test)
y_pred = xgb_model.predict(X_valid)

# 4. 성능 평가 (예: 정확도)
acc = accuracy_score(y_valid, y_pred)
print(f"정확도: {acc:.4f}")
```
