파이썬 머신러닝·딥러닝에서 predict()는 학습이 끝난 모델에 새 데이터(X)를 넣었을 때, 모델이 추론한 결과값을 내놓는 메서드예요. 보통 fit()으로 먼저 학습을 시킨 뒤 predict()로 예측값을 뽑아냅니다. [1] (https://wikidocs.net/223384), [2] (https://kyhh1229.tistory.com/entry/sklearn-predict), [3] (https://m.blog.naver.com/moneytree1004/223116416675)

핵심 역할과 반환값

• 회귀 모델: 입력값에 대응하는 연속적인 숫자(예: 집값, 온도)를 반환해요.
• 분류 모델: 입력 데이터가 속할 클래스나 범주(예: 0 또는 1, 붓꽃 품종)를 반환해요.
• 딥러닝(Keras 등): 모델 구조에 따라 클래스별 확률이나 예측값 배열을 반환할 수 있어요. [1] (https://powerdeng.tistory.com/133), [2] (https://thebook.io/080328/0390/), [3] (https://www.inflearn.com/community/questions/1067875/predict-proba-%EC%99%80-predict-%EC%B0%A8%EC%9D%B4), [4] (https://kyhh1229.tistory.com/entry/sklearn-predict)

predict_proba()와의 차이

분류 모델에서는 predict_proba()와 함께 쓰이는 경우가 많아요. [1] (https://www.inflearn.com/community/questions/1067875/predict-proba-%EC%99%80-predict-%EC%B0%A8%EC%9D%B4), [2] (https://velog.io/@ssom_d/Python-predict-vs-predictproba-%EC%B0%A8%EC%9D%B4)
• predict(): 최종 선택된 클래스/값을 바로 돌려줘요.
• predict_proba(): 각 클래스에 속할 확률을 돌려줘요. predict vs predict_proba 차이 글(velog 글)에서도 이 차이를 간단히 비교해 볼 수 있어요. [1] (https://www.inflearn.com/community/questions/1067875/predict-proba-%EC%99%80-predict-%EC%B0%A8%EC%9D%B4), [2] (https://velog.io/@ssom_d/Python-predict-vs-predictproba-%EC%B0%A8%EC%9D%B4)

간단한 사용 예시

python
model.fit(X_train, y_train)  # 학습
y_pred = model.predict(X_test)  # 새 데이터(테스트셋)에 대한 예측 결과 반환
코드를 사용할 때는 주의가 필요합니다.
predict()에 넣는 데이터에는 정답(y)이 포함되지 않은 입력 특성(X)만 넣어야 해요. [1] (https://wikidocs.net/223384)
보고 계신 코드 스니펫이나 사용 중인 라이브러리(scikit-learn, Keras, PyTorch 등)를 알려주시면, 해당 코드에서 predict()가 정확히 어떤 값을 돌려주는지 더 구체적으로 설명해 드릴 수 있어요.
