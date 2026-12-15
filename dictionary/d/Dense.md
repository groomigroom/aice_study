텐서플로우 케라스(TensorFlow Keras)의 레이어 모듈에서 전결합층(완전 연결 계층, Fully Connected Layer)을 구현하는 Dense 클래스를 현재 파이썬 코드로 불러오는 명령어입니다. [1] (https://aidalab.tistory.com/76), [2] (https://cn-c.tistory.com/78), [3] (https://wikidocs.net/192928), [4] (https://thebook.io/080244/0209/)

구문 분해

• from tensorflow.keras.layers: TensorFlow 안의 고수준 신경망 API인 Keras에서 각종 층(Layer)을 모아둔 패키지 경로입니다.
• import Dense: 그중 입력 뉴런과 출력 뉴런이 모두 연결된 기본 층을 만드는 Dense 클래스를 가져옵니다. [1] (https://www.ultralytics.com/ko/glossary/keras), [2] (https://cn-c.tistory.com/78), [3] (https://aidalab.tistory.com/76), [4] (https://wikidocs.net/192928), [5] (https://thebook.io/080244/0209/)

Dense가 하는 일

• 앞 층의 입력 벡터에 가중치 행렬 곱과 편향(bias)을 더한 뒤, 지정한 활성화 함수(ReLU, sigmoid, softmax 등)를 거쳐 출력값을 계산합니다.
• 은닉층을 쌓거나 최종 분류·회귀 결과를 내는 출력층으로 자주 씁니다. [1] (https://hyeon-jae.tistory.com/7), [2] (https://m.blog.naver.com/okkam76/221920871226), [3] (https://cn-c.tistory.com/78), [4] (https://wikidocs.net/192928), [5] (https://thebook.io/080244/0209/)

간단한 사용 예시

python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense

model = Sequential([
    Dense(64, activation="relu", input_shape=(10,)),  # 은닉층: 뉴런 64개
    Dense(1, activation="sigmoid")                  # 출력층: 이진 분류용 1개
])
코드를 사용할 때는 주의가 필요합니다.
• 첫 번째 인자(units)는 출력 뉴런 수이고, 커질수록 표현력이 늘어나지만 과적합 위험도 함께 커질 수 있습니다.
• activation을 생략하면 선형 변환(input @ kernel + bias)만 수행합니다. [1] (https://ssongnote.tistory.com/13), [2] (https://han-py.tistory.com/207), [3] (https://cn-c.tistory.com/78), [4] (https://hyeon-jae.tistory.com/7)

같이 알아두면 좋은 점

• 대체·변형 표기: import tensorflow as tf 후 tf.keras.layers.Dense(...)로 쓰거나, from tensorflow.keras import layers로 불러와 layers.Dense(...)처럼 쓰는 방식도 같습니다.
• 다른 층과 조합: 이미지처럼 공간 구조가 있는 데이터는 Conv2D, Flatten 등으로 특징을 뽑거나 1차원으로 편 뒤 Dense를 연결하는 식으로 조합합니다.
• 더 자세한 옵션과 예제는 위키독스 머신러닝 케라스 다루기 기초 - Dense나 Codename Cathy의 keras.layers.Dense 정리에서 확인할 수 있습니다. [1] (https://wikidocs.net/192928), [2] (https://cn-c.tistory.com/78), [3] (https://hyeon-jae.tistory.com/7), [4] (https://han-py.tistory.com/207)
