```
사이킷런(scikit-learn)의 ensemble 모듈에서 랜덤 포레스트 분류기(RandomForestClassifier)를 가져와 쓰겠다는 뜻이에요.
```

# 코드 조각별 의미

* from sklearn.ensemble: 머신러닝 라이브러리 scikit-learn(sklearn) 안에서 여러 모델을 합치는 앙상블(ensemble) 기법 관련 모듈을 가리켜요.
* import RandomForestClassifier: 그중 분류(Classifier) 문제를 푸는 랜덤 포레스트 모델을 현재 코드에서 쓸 수 있게 불러와요.


# RandomForestClassifier가 하는 일

* 데이터를 무작위로 뽑아 여러 개의 의사결정나무(Decision Tree)를 만들어요.
* 각 나무가 내놓은 예측 결과를 모아 다수결 투표로 최종 클래스를 정해요.
* 나무 한 그루만 쓸 때보다 과적합을 줄이고 안정적인 분류 성능을 내는 편이에요. 

# 기본 사용 예시

```python
from sklearn.ensemble import RandomForestClassifier

model = RandomForestClassifier(random_state=42)
model.fit(X_train, y_train)
pred = model.predict(X_test)
```
