# initializer = tf.keras.initializers.GlorotUniform(seed=42)

신경망이 처음 학습을 시작할 때, 내부의 가중치(Weight)를 어떤 초기값으로 세팅할지 결정하는 도구(initializer)를 만드는 코드입니다.
* tf.keras.initializers: TensorFlow 내장 Keras 모듈에서 제공하는 가중치 초기화 도구 모음입니다.
* GlorotUniform: **자비에 균등 초기화(Xavier Uniform Initialization)**라고도 부릅니다. 입력 데이터와 출력 데이터의 노드 수에 맞춰 적절한 범위 내의 무작위(균등 분포) 숫자로 가중치를 초기화해 주는 가장 보편적인 알고리즘입니다. (초기값이 너무 크거나 작아서 학습이 안 되는 문제를 막아줍니다.)
* seed=42: 무작위 숫자를 뽑을 때 기준이 되는 난수 시드(Seed) 고정값입니다. 이 값을 42로 고정해 두면, 코드를 몇 번을 다시 실행해도 항상 똑같은 초기값이 생성되어 학습 결과를 재현(비교)하기 쉬워집니다. (42는 프로그래밍 세계에서 관습적으로 자주 쓰는 숫자일 뿐, 다른 숫자를 써도 무방합니다.)
