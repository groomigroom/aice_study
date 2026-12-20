```python
from sklearn.metrics import f1_score
from sklearn.ensemble import RandomForestClassifier

# 1. 모델 학습 및 예측 (예시: 고객 등급 A, B, C 예측)
model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)
y_pred = model.predict(X_valid)

# 2. F1 Score 계산 (다중 분류)
# average='macro' : 각 클래스별 F1 점수의 단순 평균 (AICE 시험에서 가장 빈출)
f1_macro = f1_score(y_valid, y_pred, average='macro')

# average='weighted' : 클래스별 데이터 수(가중치)를 반영한 평균 (불균형 데이터에 유용)
f1_weighted = f1_score(y_valid, y_pred, average='weighted')

print("F1 Score (Macro):", f1_macro)
print("F1 Score (Weighted):", f1_weighted)
```
