```python
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score

# 1. 모델 학습
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)

# 2. 검증 데이터로 예측 (예측 클래스 반환)
y_pred = model.predict(X_val)

# 3. 정확도 계산 (y_true=실제값, y_pred=예측값)
acc = accuracy_score(y_val, y_pred)
print(f"정확도: {acc:.4f}")
```
