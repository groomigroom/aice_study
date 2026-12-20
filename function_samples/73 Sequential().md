```python
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout

# 1. 순차적 모델 생성
model = Sequential()

# 2. 입력층 및 은닉층 추가 (X_train의 컬럼 수에 맞춰 input_shape 설정)
model.add(Dense(64, activation='relu', input_shape=(X_train.shape[1],)))
model.add(Dropout(0.2))  # 과적합 방지 (문제 조건에 있을 때만 추가)
model.add(Dense(32, activation='relu'))

# 3. 출력층 추가 (이진 분류)
model.add(Dense(1, activation='sigmoid'))

# 4. 모델 컴파일
model.compile(optimizer='adam', 
              loss='binary_crossentropy', 
              metrics=['accuracy'])
```
