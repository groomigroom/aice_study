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

-----------------
-----------------
-----------------

### **11. 모델의 해석력과 개선 방향을 이해하기 위해 RandomForest 모델의 변수중요도를 파악하려고 합니다.** 
### **&nbsp;&nbsp;&nbsp;&nbsp;아래 가이드에 따라 코드의 오류를 정정하세요.**

* **

- 변수중요도 점수와 변수 이름을 매핑하여 DataFrame을 만드세요.
- 변수중요도 점수를 기준으로 top 10개만 선정하고 내림차순으로 정렬하세요.
- 변수중요도 점수를 막대 그래프로 시각화하세요.
- 출력된 그래프에서 가장 높은 중요도를 보이는 feature명을 '답안11' 변수에 저장해 주세요.
   - 예시) 답안11 = 'data'
---

```python
# [11번 샘플 코드] 

fi = pd.DataFrame({'feature': X.columns, 'importance': rf.feature_importances_})
fi = fi.sort_values('importance', ascending=False)[:10]
sns.barplot(x='importance', y='feature', data=fi, palette='viridis')

답안11 = 'Speed_Per_Hour'
```


### **12. 앞서 학습시킨 DecisionTree와 RandomForest 모델의 성능을 평가하려고 합니다.**
### **&nbsp;&nbsp;&nbsp;&nbsp;아래 가이드에 따라 각 모델의 MAE(Mean Absolute Error)를 산출하는 코드의 오류를 정정하세요.**

* **
- 성능 평가는 검증데이터셋을 활용하세요
- 앞서 만든 DecisionTree 모델로 y값을 예측하고, 그 결과를 y_pred_dt 변수에 저장하세요
- 검증 정답(y_valid)과 예측값(y_pred_dt)의 MAE를 구하고 dt_mae 변수에 저장하세요
- 앞서 만든 RandomForest 모델로 y값을 예측하고, 그 결과를 y_pred_rf에 저장하세요
- 검증 정답(y_valid)과 예측값(y_pred_rf)의 MAE를 구하고 rf_mae 변수에 저장하세요
- 2개 모델의 MAE값을 출력하세요.
- 두 모델의 MAE 결과를 비교했을 때, 성능이 더 우수한 모델의 이름을 '답안12' 변수에 저장해 주세요.
  - 예시) 답안12 = 'model'
---

```python
# [12 샘플 코드]

y_pred_dt = dt.predict(X_valid)
y_pred_rf = rf.predict(X_valid)

from sklearn.metrics import mean_absolute_error

dt_mae = mean_absolute_error(y_valid, y_pred_dt)
rf_mae = mean_absolute_error(y_valid, y_pred_rf)


print(dt_mae)
print(rf_mae)

답안12 = 'RandomForest'
```
