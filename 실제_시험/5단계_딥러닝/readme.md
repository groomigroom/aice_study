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
