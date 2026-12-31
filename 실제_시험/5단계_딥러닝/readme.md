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
# 뉴런 64개
model.add(Dropout(0.1))
model.add(Dense(32, activation='selu'))
model.add(Dense(16, activation='selu'))
model.add(Dense(1, activation='linear'))

estop = EarlyStopping(monitor='val_loss', patience=9)
model.compile(optimizer='adam', loss='mean_squared_error', metrics = ['mse'])

history = model.fit(X_train, y_train, batch_size=128, epochs=30, 
                    validation_data=(X_valid, y_valid), callbacks=[estop])

```
