```
텐서플로의 케라스 API에서 층(layer)을 순서대로 쌓아 올리는 신경망 모델 클래스 Sequential을 가져오라는 뜻입니다.
```
* from tensorflow.keras: 텐서플로 안의 고수준 딥러닝 API인 케라스 모듈을 가리킵니다.
* import Sequential: 그 안에서 순차 구조 모델을 만드는 Sequential 클래스를 현재 파일에서 바로 Sequential(...)로 쓸 수 있게 불러옵니다.

# 기본 사용 예시

```python
from tensorflow.keras import Sequential
from tensorflow.keras.layers import Dense

model = Sequential([
    Dense(64, activation="relu", input_shape=(100,)),
    Dense(10, activation="softmax")
])
```
또는 model = Sequential()로 만든 뒤 model.add(...)로 층을 하나씩 추가할 수도 있습니다.

# 알아두면 좋은 점

* 비슷한 표기: from tensorflow.keras.models import Sequential과 같은 의미로 쓰이는 경우가 많습니다.
* 적합한 경우: 입력에서 출력까지 한 줄로 이어지는 단순한 모델에 맞습니다. 입력·출력이 여러 개이거나 갈라졌다 합쳐지는 구조라면 Functional API를 씁니다. 

---------------
-------------
------------
비어있는 모델 뼈대 생성

python
model = Sequential()
코드를 사용할 때는 주의가 필요합니다.
• Sequential(): 층(Layer)을 순차적으로(위에서 아래로, 또는 왼쪽에서 오른쪽으로 차곡차곡) 쌓아 올릴 수 있는 비어있는 딥러닝 모델 객체를 생성하여 model이라는 변수에 담습니다.
