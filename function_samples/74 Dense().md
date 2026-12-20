```python
import tensorflow as tf
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout

# 모델 생성
model = Sequential([
    # 첫 번째 은닉층: input_shape 필수 지정 (예: 입력 변수가 15개인 경우)
    Dense(units=128, activation='relu', input_shape=(15,)),
    Dropout(0.2), # 과적합 방지를 위해 시험에서 자주 함께 쓰임
    
    # 두 번째 은닉층: units=만 생략하고 숫자만 적기도 함
    Dense(64, activation='relu'),
    
    # 출력층: 이진 분류이므로 뉴런 1개, 활성화 함수는 'sigmoid'
    Dense(1, activation='sigmoid')
])

# 컴파일
model.compile(optimizer='adam', loss='binary_crossentropy', metrics=['accuracy'])
```
