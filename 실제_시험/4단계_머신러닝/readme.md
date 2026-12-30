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
```
머신러닝에서 변수중요도(Feature Importance)는 각 입력 변수가 모델의 예측이나 분류 결과에 얼마나 크게 기여했는지를 수치화한 지표예요. 쉽게 말해 "모델이 답을 맞힐 때 어떤 컬럼을 제일 많이 참고했는가"를 보여줍니다. [1] (https://wikidocs.net/276601), [2] (https://modigliani-dx-workshop.tistory.com/entry/%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D-%EA%B8%B0%EB%B0%98-%EB%8D%B0%EC%9D%B4%ED%84%B0-%ED%83%90%EC%83%89-%EB%B3%80%EC%88%98-%EC%A4%91%EC%9A%94%EB%8F%84-Feature-Importance)

핵심 포인트

• 블랙박스 해석: 모델이 어떤 근거로 판단했는지 파악해 설명력을 높입니다.
• 상대적 기여도: 보통 트리 기반 모델에서는 전체 변수 중요도의 합이 1이 되도록 산출되며, 값이 클수록 영향력이 큽니다.
• 방향성은 별도 확인: 중요도가 높다고 해서 값이 커질 때 예측이 오르는지 내리는지(+/- 방향)까지 바로 알려주지는 않습니다. [1] (https://hjfm.tistory.com/16), [2] (https://benban.tistory.com/66), [3] (https://wikidocs.net/276601)

대표 측정 방식

• 불순도 기반(MDI / feature_importances_): 결정 트리·랜덤 포레스트·부스팅 계열에서 노드를 나눌 때 지니 불순도나 엔트로피가 줄어든 평균량으로 계산합니다. 빠르지만 범주 수가 많은 변수에 치우칠 수 있습니다. [1] (https://hjfm.tistory.com/16), [2] (https://modigliani-dx-workshop.tistory.com/entry/%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D-%EA%B8%B0%EB%B0%98-%EB%8D%B0%EC%9D%B4%ED%84%B0-%ED%83%90%EC%83%89-%EB%B3%80%EC%88%98-%EC%A4%91%EC%9A%94%EB%8F%84-Feature-Importance), [3] (https://velog.io/@koblue/ML-%EB%B3%80%EC%88%98-%EC%A4%91%EC%9A%94%EB%8F%84Feature-importance), [4] (https://benban.tistory.com/66)
• 순열 중요도(Permutation Importance): 특정 변수 값만 무작위로 섞었을 때 모델 성능이 얼마나 떨어지는지로 봅니다. 모델 종류와 무관하게 쓰기 좋습니다. [1] (https://velog.io/@koblue/ML-%EB%B3%80%EC%88%98-%EC%A4%91%EC%9A%94%EB%8F%84Feature-importance), [2] (https://benban.tistory.com/66)
• 변수 제거 중요도(Drop-column Importance): 해당 변수를 빼고 재학습했을 때의 성능 하락을 봅니다. 직관적이지만 연산 비용이 큽니다. [1] (https://velog.io/@koblue/ML-%EB%B3%80%EC%88%98-%EC%A4%91%EC%9A%94%EB%8F%84Feature-importance), [2] (https://benban.tistory.com/66)
• SHAP 등 설명 기법: 전역 중요도뿐 아니라 개별 예측 단위의 기여도까지 함께 볼 때 자주 씁니다. [1] (https://silvercoding.tistory.com/69)

활용 예시와 주의할 점

• 활용: 매출 예측에서 날씨·프로모션의 비중 파악, 하위 변수 제거를 통한 변수 선택(Feature Selection) 및 과적합 완화. [1] (https://wikidocs.net/273832), [2] (https://modigliani-dx-workshop.tistory.com/entry/%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D-%EA%B8%B0%EB%B0%98-%EB%8D%B0%EC%9D%B4%ED%84%B0-%ED%83%90%EC%83%89-%EB%B3%80%EC%88%98-%EC%A4%91%EC%9A%94%EB%8F%84-Feature-Importance), [3] (https://www.inflearn.com/community/questions/96496/%EB%9E%9C%EB%8D%A4%ED%8F%AC%EB%A0%88%EC%8A%A4%ED%8A%B8%EC%99%80-%EB%B3%80%EC%88%98%EC%A4%91%EC%9A%94%EB%8F%84-feature-importance?srsltid=AY6E9623rTmuUxDR2jVWy1usKv2CYfIdi-lwWHPfBBxCbl4TtgEgdilv)
• 주의: 변수 간 상관관계가 크면 중요도가 분산되거나 왜곡될 수 있고, "중요도가 높다 = 인과관계가 있다"로 바로 단정하면 안 됩니다. 자세한 계산 차이는 변수 중요도 비교 정리나 머신러닝 변수 중요도 해설에서 함께 볼 수 있습니다. [1] (https://modigliani-dx-workshop.tistory.com/entry/%EB%A8%B8%EC%8B%A0%EB%9F%AC%EB%8B%9D-%EA%B8%B0%EB%B0%98-%EB%8D%B0%EC%9D%B4%ED%84%B0-%ED%83%90%EC%83%89-%EB%B3%80%EC%88%98-%EC%A4%91%EC%9A%94%EB%8F%84-Feature-Importance), [2] (https://velog.io/@koblue/ML-%EB%B3%80%EC%88%98-%EC%A4%91%EC%9A%94%EB%8F%84Feature-importance), [3] (https://benban.tistory.com/66)
원하시면 사용 중인 모델 종류나 분석 목적(해석·변수 제거·SHAP 비교)을 알려주세요. 그에 맞춰 어떤 중요도 지표를 쓰는 게 맞는지 구체적으로 정리해 드릴게요.
```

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

```
MAE(Mean Absolute Error, 평균 절대 오차)는 모델의 예측값이 실제 정답과 얼마나 차이가 
나는지(오차)를 나타내는 지표이므로, 숫자가 작을수록 예측이 더 정확하고 성능이 좋기 때문입니다.

1. MAE(평균 절대 오차)의 의미

• 계산 방식: 실제 정답(y_valid)에서 모델이 예측한 값(y_pred)을 뺀 뒤, 절댓값을 씌워 평균을 낸 값입니다.
\(\text{MAE}=\frac{1}{n}\sum _{i=1}^{n}|{}y_{\text{실제}}-y_{\text{예측}}|{}\)
• 직관적 해석: 모델이 정답을 맞힐 때 평균적으로 틀리는 정도(오차 크기)를 뜻합니다.

2. 두 모델의 결과 비교

• DecisionTree (dt_mae): 약 109.70만큼 평균적으로 실제값과 차이가 남 (오차가 큼)
• RandomForest (rf_mae): 약 59.17만큼 평균적으로 실제값과 차이가 남 (오차가 작음)
즉, RandomForest 모델이 DecisionTree 모델보다 실제 정답에 훨씬 가깝게 예측했다는 의미이므로 성능이 더 우수합니다.

💡 AICE 시험 팁: 지표별 성능 판단 기준

회귀(Regression)와 분류(Classification) 문제에서 자주 나오는 평가 지표는 숫자가 작을수록 좋은지, 클수록 좋은지 구분해 두어야 합니다.

구분	평가 지표	성능이 좋은 기준	설명
오차(손실) 지표	MAE, MSE, RMSE	작을수록 좋음 (0에 가까울수록)	틀린 정도(에러)를 측정
정확도(설명력) 지표	R² Score, Accuracy, F1-score	클수록 좋음 (1에 가까울수록)	맞힌 비율 및 설명력을 측정

AICE 시험 대비를 위해 다른 회귀/분류 평가 지표(MSE, RMSE, R², F1-score 등)의 해석 방법이나 모델 성능 개선 팁도 함께 정리해 드릴까요?

```
