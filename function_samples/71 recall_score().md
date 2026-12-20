```python
from sklearn.metrics import recall_score

# 모델 예측 수행
y_pred = model.predict(X_valid)

# 1) 클래스별 재현율의 단순 평균 (불균형 데이터에서 소수 클래스도 동등하게 평가)
recall_macro = recall_score(y_valid, y_pred, average='macro')

# 2) 클래스별 데이터 개수에 따른 가중 평균 (클래스 불균형 반영)
recall_weighted = recall_score(y_valid, y_pred, average='weighted')

print("Macro Recall:", recall_macro)
print("Weighted Recall:", recall_weighted)
```
