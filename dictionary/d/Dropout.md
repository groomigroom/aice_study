```
Dropout은 딥러닝 모델이 학습 데이터에만 너무 과하게
맞춰지는 과적합(Overfitting)을 방지하는 역할을 합니다.
AICE 시험 관점에서 핵심만 정리해 드립니다.
```
# 작동 원리
```
• 학습(Training) 시: 지정한 비율(예: Dropout(0.2)는 20%)만큼 무작위로 뉴런(노드)을 비활성화(0으로 만듦)하여 학습에서 제외합니다.
• 예측/평가(Evaluation) 시: 비활성화 없이 모든 뉴런을 정상적으로 사용하여 결과를 예측합니다. (Keras가 알아서 처리하므로 따로 설정할 필요는 없습니다.)
```
# 왜 사용하나요?
```
• 특정 뉴런(특성)에만 지나치게 의존하는 현상을 막아줍니다.
• 매 학습 단계마다 조금씩 다른 구조의 신경망으로 학습하는 효과(앙상블 효과)를 주어, 새로운 데이터(검증/테스트 데이터)에 대한 일반화 성능을 높입니다.
```
# AICE 시험 코드 활용 예시
```
보통 Dense 층 바로 다음에 배치하여 사용합니다.
```
```python
from tensorflow.keras.models import Sequential
from tensorflow.keras.layers import Dense, Dropout

model = Sequential()
model.add(Dense(64, activation='relu', input_dim=X.shape[1]))
model.add(Dropout(0.2))  # 앞선 Dense 층의 뉴런 중 20%를 무작위로 비활성화
model.add(Dense(32, activation='relu'))
model.add(Dropout(0.2))  # 20% 비활성화
model.add(Dense(1))
```
```
• 시험 팁: AICE 실기 문제에서는 보통 *"은닉층 뒤에 Dropout(0.2)를 추가하시오"*처럼 비율과 위치를 지시문으로 명확하게 알려줍니다.
AICE 시험 대비를 위해 더 자세히 알고 싶은 부분이 있다면 말씀해 주세요:
Dropout 비율(0.2, 0.5 등)을 정하는 기준과적합을 막는 또 다른 방법인 EarlyStopping이나 BatchNormalization과의 차이점실제 AICE 기출/예제 모델링 코드 전체 흐름 설명
```
