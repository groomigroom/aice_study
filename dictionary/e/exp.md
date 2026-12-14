np.exp는 NumPy(np)에서 자연상수 e(약 2.71828)를 밑으로 하는 지수함수 $(\(e^{x}\))$를 계산하는 함수예요.
숫자 하나뿐만 아니라 리스트나 넘파이 배열에 넣으면 각 원소마다 \(e^{x}\)를 한 번에 계산해 줍니다. [1] (https://woogong80.tistory.com/277), [2] (https://www.reddit.com/r/learnpython/comments/e39zis/what_npexp_does/?tl=ko), [3] (https://wooono.tistory.com/214), [4] (https://cosmosproject.tistory.com/331), [5] (https://www.youtube.com/watch?v=TXR_NHnHnEM)

핵심 특징

• 수식 의미: 입력값 x를 넣으면 \(e^{x}\)를 반환해요. 예를 들어 np.exp(0)은 1.0, np.exp(1)은 약 2.71828이 나와요.
• 배열 연산(Element-wise): 배열을 넣어도 반복문 없이 요소별로 각각 지수값을 구해 새 배열로 돌려줘요.
• 로그와의 관계: 자연로그(np.log)의 역연산이라, 로그로 바뀐 값을 다시 원래 스케일로 되돌릴 때 자주 써요.
• 머신러닝 활용: 시그모이드(Sigmoid)나 소프트맥스(Softmax) 같은 활성화 함수·확률 계산에 자주 쓰여요. [1] (https://steadiness-193.tistory.com/224), [2] (https://ncs10042.tistory.com/78), [3] (https://python.realjourney.co.kr/entry/NumPy-%EB%B0%B0%EC%97%B4%EC%9D%98-%EC%A7%80%EC%88%98-%EC%97%B0%EC%82%B0-%EC%88%98%ED%96%89%ED%95%98%EA%B8%B0-npexp-%EC%82%AC%EC%9A%A9-%EB%B0%8F-%EC%84%A4%EB%AA%85), [4] (https://www.reddit.com/r/learnpython/comments/e39zis/what_npexp_does/?tl=ko), [5] (https://wooono.tistory.com/214), [6] (https://www.youtube.com/watch?v=TXR_NHnHnEM)

간단한 예시

python
import numpy as np

print(np.exp(0))  # 1.0
print(np.exp(1))  # 2.718281828459045
print(np.exp(np.array([0, 1, 2])))  # [ 1. 2.71828183 7.3890561 ]
코드를 사용할 때는 주의가 필요합니다.
자세한 사용법이나 예제가 궁금하다면 numpy.exp 개념 및 사용방법 글도 참고해 보세요. [1] (https://wooono.tistory.com/214)
보시는 코드나 수식 맥락을 알려주시면, 해당 상황에서 np.exp가 어떤 역할을 하는지 더 딱 맞게 풀어드릴 수 있어요.
