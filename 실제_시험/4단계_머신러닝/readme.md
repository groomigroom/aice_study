# 4단계 머신러닝

```
model = 모델() -> fit -> predict -> 평가의 동일 패턴

회귀 (LineaderReg, RFR, XGB)

분류 (LogReg, RFC, GBC, KNN)
```

```python
# [10-1 샘플 코드] 

from sklearn.tree import DecisionTreeRegressor
dt = DecisionTreeRegressor(max_depth=5, min_samples_split=3, random_state=120)
dt.fit(X_train, y_train)

```

```python
# [10-2 샘플 코드] 

from sklearn.ensemble import RandomForestRegressor
rf = RandomForestRegressor(max_depth=5, min_samples_split=3, random_state=120)
rf.fit(X_train, y_train)
```
