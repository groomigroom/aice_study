```
텐서플로우 케라스(TensorFlow Keras)의 레이어 모듈에서 전결합층(완전 연결 계층,
Fully Connected Layer)을 구현하는 Dense 클래스를 현재 파이썬 코드로 불러오는 명령어입니다. 
```

# 구문 분해

* from tensorflow.keras.layers: TensorFlow 안의 고수준 신경망 API인 Keras에서 각종 층(Layer)을 모아둔 패키지 경로입니다.
* import Dense: 그중 입력 뉴런과 출력 뉴런이 모두 연결된 기본 층을 만드는 Dense 클래스를 가져옵니다.

# Dense가 하는 일

* 앞 층의 입력 벡터에 가중치 행렬 곱과 편향(bias)을 더한 뒤, 지정한 활성화 함수(ReLU, sigmoid, softmax 등)를 거쳐 출력값을 계산합니다.
* 은닉층을 쌓거나 최종 분류·회귀 결과를 내는 출력층으로 자주 씁니다. 

# 간단한 사용 예시

```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

model = Sequential([
    Dense(64, activation="relu", input_shape=(10,)),  # 은닉층: 뉴런 64개
    Dense(1, activation="sigmoid")                  # 출력층: 이진 분류용 1개
])
```
* 첫 번째 인자(units)는 출력 뉴런 수이고, 커질수록 표현력이 늘어나지만 과적합 위험도 함께 커질 수 있습니다.
* activation을 생략하면 선형 변환(input @ kernel + bias)만 수행합니다.

# 같이 알아두면 좋은 점

* 대체·변형 표기: import tensorflow as tf 후 tf.keras.layers.Dense(...)로 쓰거나, from tensorflow.keras import layers로 불러와 layers.Dense(...)처럼 쓰는 방식도 같습니다.
* 다른 층과 조합: 이미지처럼 공간 구조가 있는 데이터는 Conv2D, Flatten 등으로 특징을 뽑거나 1차원으로 편 뒤 Dense를 연결하는 식으로 조합합니다.
---------
---------
----------
# 모델에 신경망 층(Layer) 추가 기능 예시
```python
model.add(Dense(units=1, input_shape=(1,), kernel_initializer=initializer))
```
비어있는 model에 실제 연산을 수행할 신경망 층 하나를 끼워 넣는(add) 핵심 코드입니다.
* model.add(...): Sequential 모델에 새로운 층을 하나 추가하는 함수입니다.
* Dense(...): **완전 연결 층(Fully Connected Layer)**을 의미합니다. 이전 층의 모든 입력 노드와 현재 층의 모든 출력 노드가 빠짐없이 연결되는 가장 기본적인 신경망 층입니다.
* units=1: 이 층에서 출력으로 내보낼 뉴런(노드)의 개수를 1개로 설정합니다. 즉, 최종 결과값이 1개의 숫자로 나옵니다.
* input_shape=(1,): 모델에 **들어오는 입력 데이터의 형태(차원)**를 지정합니다. (1,)은 1차원 데이터(특성 1개짜리 데이터, 예: 공부 시간 1개만 입력해서 시험 점수를 예측할 때)를 의미합니다. 파이썬 문법상 요소가 1개인 튜플(Tuple)을 만들 때는 반드시 뒤에 쉼표(,)를 붙여야 하므로 (1)이 아닌 (1,)로 표기합니다.
* 참고: input_shape는 모델의 맨 첫 번째 층에만 적어주면 됩니다.
* kernel_initializer=initializer: 이 층의 가중치(커널, Kernel)를 초기화할 때, 위 2번 줄에서 미리 만들어 둔 GlorotUniform(seed=42) 방식을 적용하겠다는 뜻입니다.

-----------
-----------
-----------
# input_dim

model.add(Dense(64, activation='selu', input_dim=X.shape[1]))

input_dim은 모델에 들어가는 입력 데이터(독립변수, 특성)의 개수
