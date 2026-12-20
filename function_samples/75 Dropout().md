# 이진 분류 (Binary Classification) 예시
```python
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout

# 모델 구성
model = Sequential()

# 입력층 + 첫 번째 은닉층
model.add(Dense(64, activation='relu', input_shape=(X_train.shape[1],)))
model.add(Dropout(0.3))  # 30%의 뉴런을 무작위로 비활성화

# 두 번째 은닉층
model.add(Dense(32, activation='relu'))
model.add(Dropout(0.2))  # 20%의 뉴런을 무작위로 비활성화

# 출력층 (이진 분류이므로 노드 1개, sigmoid 사용)
model.add(Dense(1, activation='sigmoid'))

# 컴파일 및 학습
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
history = model.fit(X_train, y_train, epochs=20, batch_size=32, validation_data=(X_val, y_val))
```
# 다중 분류 (Multi-class Classification) 예시
```python
model = Sequential([
    Dense(128, activation='relu', input_shape=(X_train.shape[1],)),
    Dropout(0.5),  # 50% 드롭아웃 적용
    Dense(64, activation='relu'),
    Dropout(0.3),  # 30% 드롭아웃 적용
    Dense(3, activation='softmax')  # 클래스가 3개인 경우
])

model.compile(optimizer='adam', loss='categorical_crossentropy', metrics=['accuracy'])

```
