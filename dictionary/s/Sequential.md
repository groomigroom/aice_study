텐서플로의 케라스 API에서 층(layer)을 순서대로 쌓아 올리는 신경망 모델 클래스 Sequential을 가져오라는 뜻입니다. [1] (https://thebook.io/080443/0038/), [2] (https://codingalzi.github.io/dlp2/working_with_keras.html), [3] (https://wikidocs.net/192931)
• from tensorflow.keras: 텐서플로 안의 고수준 딥러닝 API인 케라스 모듈을 가리킵니다.
• import Sequential: 그 안에서 순차 구조 모델을 만드는 Sequential 클래스를 현재 파일에서 바로 Sequential(...)로 쓸 수 있게 불러옵니다. [1] (https://seanpark11.tistory.com/88), [2] (https://www.databricks.com/kr/blog/what-is-keras-model), [3] (https://velog.io/@pswo1021/Keras%EB%A1%9C-%EB%AA%A8%EB%8D%B8-%EC%84%A4%EA%B3%84%ED%95%98%EA%B8%B0), [4] (https://thebook.io/080443/0038/), [5] (https://wikidocs.net/192931)

기본 사용 예시

python
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense

model = Sequential([
    Dense(64, activation="relu", input_shape=(100,)),
    Dense(10, activation="softmax")
])
코드를 사용할 때는 주의가 필요합니다.
또는 model = Sequential()로 만든 뒤 model.add(...)로 층을 하나씩 추가할 수도 있습니다. [1] (https://wikidocs.net/192931), [2] (https://bigcat5312.tistory.com/108), [3] (https://velog.io/@pswo1021/Keras%EB%A1%9C-%EB%AA%A8%EB%8D%B8-%EC%84%A4%EA%B3%84%ED%95%98%EA%B8%B0)

알아두면 좋은 점

• 비슷한 표기: from tensorflow.keras.models import Sequential과 같은 의미로 쓰이는 경우가 많습니다.
• 적합한 경우: 입력에서 출력까지 한 줄로 이어지는 단순한 모델에 맞습니다. 입력·출력이 여러 개이거나 갈라졌다 합쳐지는 구조라면 Functional API를 씁니다. [1] (https://www.tensorflow.org/guide/keras/sequential_model?hl=ko), [2] (https://thebook.io/080443/0038/), [3] (https://wikidocs.net/192931), [4] (https://sallysooo.tistory.com/121), [5] (https://bigcat5312.tistory.com/108)
자세한 구성법은 TensorFlow Core Sequential 모델 가이드나 위키독스 머신러닝 케라스 다루기 기초에서 확인할 수 있습니다. [1] (https://www.tensorflow.org/guide/keras/sequential_model?hl=ko), [2] (https://wikidocs.net/192931)
