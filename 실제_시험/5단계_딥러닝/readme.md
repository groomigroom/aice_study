# 5단계 딥러닝

```
Sequential -> Dense/Dropout
-> compile -> it 고정 흐름

회귀/분류 템플릿 별로 1개씩 틀 잡아 놓기

(출력층/loss만 교체)
```

---------------
------------
------------

### **13. 실주행시간(Time_Driving)을 예측하는 딥러닝 모델을 만들려고 합니다.**
### **&nbsp;&nbsp;&nbsp;&nbsp;아래 토폴로지 다이어그램과 가이드를 참고해서 모델링 코드를 작성하여 모델 학습을 수행하세요.**
* **
- tensorflow framework를 사용하고 하단의 토폴로지 그림과 동일한 딥러닝 모델을 구현하세요
- 히든 레이어의 activation 함수는 'selu'를, 마지막 아웃풋 레이어의 activation 함수는 'linear'를 사용하세요
- EarlyStopping 함수를 사용해서 9번의 epoch 동안 모니터링 지표(val_loss)가 향상되지 않을 경우 훈련을 중지하도록 설정하고 estop 변수에 저장하세요
- optimizer는 adam, metrics는 mse, loss는 mean_squared_error로 지정해서 모델을 컴파일하세요
- 다음 조건에 따라 모델을 학습하고 학습정보는 history 변수에 저장하세요
    - batch_size : 128
    - epoch : 30
- 안내된 내용 외 별도의 파라미터를 입력하지 마세요
---

```python
import tensorflow as tf
from tensorflow.keras.models import Sequential, load_model
from tensorflow.keras.layers import Dense, Activation, Dropout, BatchNormalization
from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
from tensorflow.keras.utils import to_categorical

tf.random.set_seed(1)
```
```python
# [13번 샘플 코드]

model = Sequential()
model.add(Dense(64, activation='selu', input_dim=X.shape[1]))
# 뉴런 64개 노드 64개
'''
################################# 분석하기 ################################# 
X.shape[1]은 입력 데이터(X)의 특성(컬럼) 개수를 모델에 알려주기 위해 들어갑니다.
딥러닝 모델의 첫 번째 층(Dense)을 쌓을 때는 입력으로 들어오는 데이터가 몇 개의 피처(열)로 구성되어 있는지 반드시 지정(input_dim 또는 input_shape)해야 합니다.

상세 이유

• X.shape의 구조: X는 2차원 데이터(표 형태)이므로 X.shape는 (행의 개수, 열의 개수) 형태의 튜플을 반환합니다.
	• X.shape[0]: 전체 데이터 샘플(행)의 수
	• X.shape[1]: 모델에 입력될 변수(컬럼/피처)의 수
• 동적 크기 지정: 컬럼의 개수를 직접 세어서 숫자로 적을 수도 있지만(예: input_dim=15), 전처리 과정에서 컬럼이 추가되거나 삭제될 수 있습니다. X.shape[1]을 사용하면 숫자를 일일이 세지 않고도 현재 X의 열 개수를 자동으로 정확하게 가져올 수 있어 실수를 방지합니다.
• df_preset.drop과의 연관성: X = df_preset.drop('Time_Driving', axis=1) 코드로 정답 컬럼(Time_Driving)을 제외한 나머지 컬럼들만 X에 담았기 때문에, X.shape[1]은 곧 예측에 사용할 실제 입력 변수의 개수가 됩니다.

요약

"첫 번째 은닉층(Dense(64))으로 들어오는 입력 변수가 총 몇 개인지 자동으로 맞춰주기 위해 input_dim=X.shape[1]을 사용합니다."
혹시 이 문제의 나머지 전체 모델링 코드(토폴로지 구성, EarlyStopping, compile, fit) 작성 방법이나 검증이 필요하시면 알려주세요. 시험 가이드 조건에 맞춰 바로 확인해 드릴 수 있습니다.

'''
model.add(Dropout(0.1))
model.add(Dense(32, activation='selu'))
model.add(Dense(16, activation='selu'))
model.add(Dense(1, activation='linear'))

estop = EarlyStopping(monitor='val_loss', patience=9)
model.compile(optimizer='adam', loss='mean_squared_error', metrics = ['mse'])

history = model.fit(X_train, y_train, batch_size=128, epochs=30, 
                    validation_data=(X_valid, y_valid), callbacks=[estop])

```

# Dropout 의미

https://github.com/groomigroom/aice_study/blob/main/dictionary/d/Dropout.md

# 해석

```
실주행시간(Time_Driving)을 예측하는 회귀(Regression) 딥러닝 모델을 만들고 학습시키는 코드예요. 위에서 아래로 한 줄씩 뜯어볼게요. [1] (https://wikidocs.net/blog/@dmdg/33832/), [2] (https://www.tensorflow.org/tutorials/customization/custom_training_walkthrough?hl=ko)

1. 라이브러리 불러오기

• import tensorflow as tf: 텐서플로우 본체를 불러와요. [1] (https://wikidocs.net/blog/@dmdg/33832/)
• from tensorflow.keras.models import Sequential, load_model
	• Sequential: 층을 순서대로 쌓는 기본 모델 클래스예요.
	• load_model: 저장해 둔 모델을 다시 불러올 때 써요(이 코드에선 직접 안 쓰임). [1] (https://wikidocs.net/195282), [2] (https://www.tensorflow.org/tutorials/customization/custom_training_walkthrough?hl=ko)
• from tensorflow.keras.layers import Dense, Activation, Dropout, BatchNormalization
	• Dense: 완전연결층(앞 층의 모든 뉴런과 연결).
	• Dropout: 학습 중 일부 뉴런을 꺼서 과적합을 막는 층.
	• Activation, BatchNormalization: 활성화 함수 레이어, 배치 정규화 레이어(이 코드에선 직접 안 쓰임). [1] (https://velog.io/@ksolar03/%EB%94%A5%EB%9F%AC%EB%8B%9D-tf.keras-%EC%A3%BC%EC%9A%94-%EB%AA%A8%EB%93%88-%EC%A0%95%EB%A6%AC)
• from tensorflow.keras.callbacks import EarlyStopping, ModelCheckpoint
	• EarlyStopping: 검증 성능이 안 오르면 학습을 조기 종료하는 콜백.
	• ModelCheckpoint: 학습 중 좋은 모델을 저장하는 콜백(이 코드에선 직접 안 쓰임). [1] (https://m.blog.naver.com/baek2sm/222013688414), [2] (https://wikidocs.net/blog/@dmdg/33832/)
• from tensorflow.keras.utils import to_categorical: 정수 레이블을 원-핫 인코딩할 때 써요(회귀 문제라 이 코드에선 안 쓰임). [1] (https://m.blog.naver.com/baek2sm/222013688414)

2. 시드 고정

• tf.random.set_seed(1): 가중치 초기화 등 텐서플로우 난수를 고정해서 실행할 때마다 비슷한 결과가 나오게 맞춰요.

3. 모델 구조 쌓기 (Sequential)

• model = Sequential(): 빈 순차 모델을 만들어요. [1] (https://www.tensorflow.org/tutorials/customization/custom_training_walkthrough?hl=ko), [2] (https://wikidocs.net/195282)
• model.add(Dense(64, activation='selu', input_dim=X.shape[1])):
	• 뉴런 64개짜리 첫 은닉층이에요.
	• activation='selu': SELU 활성화 함수를 써요.
	• input_dim=X.shape[1]: 입력 특성(컬럼) 개수를 알려줘요. X가 타깃을 뺀 2차원 테이블일 때 열 개수가 곧 입력 차원이에요.
• model.add(Dropout(0.1)): 학습할 때 뉴런의 10%를 무작위로 꺼서 과적합을 줄여요. [1] (https://velog.io/@ksolar03/%EB%94%A5%EB%9F%AC%EB%8B%9D-tf.keras-%EC%A3%BC%EC%9A%94-%EB%AA%A8%EB%93%88-%EC%A0%95%EB%A6%AC)
• model.add(Dense(32, activation='selu')) / model.add(Dense(16, activation='selu')): 각각 32개, 16개 뉴런으로 줄여가며 특징을 압축하는 은닉층이에요. 앞 층 출력 크기를 자동으로 이어받아요.
• model.add(Dense(1, activation='linear')): 출력층이에요. Time_Driving이라는 연속형 숫자 1개를 예측해야 하므로 뉴런 1개, 활성화 함수는 그대로 값을 내보내는 linear를 써요.

4. 조기 종료 설정 & 컴파일

• estop = EarlyStopping(monitor='val_loss', patience=9):
	• 검증 손실(val_loss)을 감시하다가 9번의 epoch 동안 개선이 없으면 학습을 멈춰요. [1] (https://wikidocs.net/blog/@dmdg/33832/)
• model.compile(optimizer='adam', loss='mean_squared_error', metrics = ['mse']):
	• optimizer='adam': Adam 옵티마이저로 가중치를 업데이트해요.
	• loss='mean_squared_error': 실제 학습에 쓸 손실 함수로 MSE(평균제곱오차)를 지정해요.
	• metrics=['mse']: 로그·기록용 지표로 MSE를 함께 남깁니다. [1] (https://wikidocs.net/blog/@dmdg/33832/)

5. 모델 학습

python
history = model.fit(X_train, y_train, batch_size=128, epochs=30,
                    validation_data=(X_valid, y_valid), callbacks=[estop])
코드를 사용할 때는 주의가 필요합니다.
• X_train, y_train: 학습용 입력과 정답(Time_Driving).
• batch_size=128: 데이터를 128개씩 묶어 한 번에 기울기를 계산·갱신해요.
• epochs=30: 최대 30번 전체 데이터를 반복 학습해요.
• validation_data=(X_valid, y_valid): 매 epoch 끝마다 검증 세트로 val_loss와 val_mse를 계산해요.
• callbacks=[estop]: 위에서 만든 EarlyStopping을 적용해요.
• history: epoch별 loss, mse, val_loss, val_mse 기록이 담긴 객체예요. [1] (https://wikidocs.net/blog/@dmdg/33832/)

시험에서 챙겨둘 실전 포인트

• 입력 피처 기준 맞추기: X 전체 컬럼 수와 X_train의 컬럼 수가 다르면 input_dim이 어긋날 수 있으니 전처리 순서를 확인하세요.
• 최적 가중치 복원: 위 코드엔 restore_best_weights=True가 빠져 있어서, 9번 동안 안 오르다 멈추면 최고점 시점이 아니라 마지막 epoch 시점의 가중치가 남을 수 있어요. (문제 조건에 "안내된 내용 외 별도의 파라미터를 입력하지 마세요"가 있다면 샘플 코드를 그대로 따르는 게 안전해요.)
원하시면 학습 곡선 시각화 코드나 최종 예측·평가(predict, MSE/RMSE 계산) 코드도 바로 이어서 짜 드릴 수 있어요.

```

-------------------
-------------------
-------------------

### **14. 앞서 만든 딥러닝 모델의 일반화 성능(Generalization Performance)을 평가하려고 합니다.**
### **&nbsp;&nbsp;&nbsp;&nbsp;matplotlib 라이브러리 활용해서, 학습 MSE와 검증 MSE의 변화를 그래프로 시각화하세요.**
* **
- 아래 가이드에 따라 MSE 변화를 시각화하는 코드를 완성하세요.
    - 1개의 그래프에 학습 MSE과 검증 MSE 2가지를 모두 표시하세요.
    - 위 2가지 각각의 범례를 'mse', 'val_mse'로 표시하세요.
    - 그래프의 타이틀은 'Model MSE'로 표시하세요.
    - X축에는 'Epoch'라고 표시하고 Y축에는 'MSE'라고 표시하세요.
    - 코드의 빈칸 '< blank14-1 >' 과 '< blank14-2 >'을 채우고 코드를 실행하세요.
- '< blank14-1 >', '< blank14-2 >' 빈칸에 들어갈 내용을 '답안14_1', '답안14_2' 변수에 저장해 주세요.
    - 예시) 답안14_0 = 'data'
---
```python
# [14 샘플 코드]

plt.plot(history.history["mse"])
plt.plot(history.history["val_mse"])
plt.title("Model MSE")
plt.xlabel("Epoch")
plt.ylabel("MSE")
plt.legend(['mse', 'val_mse'])
plt.show()


답안14_1 = 'history.history'
답안14_2 = 'legend'
```
