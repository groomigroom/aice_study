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
