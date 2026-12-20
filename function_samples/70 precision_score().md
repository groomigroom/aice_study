```python
from sklearn.metrics import precision_score

# 모델 예측 (예: RandomForestClassifier 등)
y_pred = model.predict(X_test)

# 정밀도(Precision) 계산 (average='binary'는 기본값이므로 생략 가능)
precision = precision_score(y_true=y_test, y_pred=y_pred, average='binary')
print('Precision:', precision)
```
