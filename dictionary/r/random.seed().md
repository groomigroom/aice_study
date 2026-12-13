```
random.seed()와 np.random.seed()는 모두 난수 생성의 시작점을 고정해
매번 같은 난수 순서가 나오게 만드는 함수입니다. 차이는 어떤 모듈의
난수 생성기를 제어하느냐에 있습니다.
```

# seed()의 의미

* 컴퓨터의 난수는 완전히 무작위가 아니라, 시작 숫자(시드)를 바탕으로 정해진 규칙에 따라 만들어지는 유사 난수입니다.
* seed(숫자)를 지정하면 난수 표의 특정 시작 위치에서 출발하게 되어, 같은 시드 값을 넣으면 항상 같은 난수 결과가 나옵니다.
* 실험이나 테스트 결과를 똑같이 재현(reproducibility)하고 싶을 때 주로 씁니다. 

# random.seed() vs np.random.seed() 차이

* random.seed(): 파이썬 표준 내장 random 모듈의 난수 생성만 고정합니다. random.random(), random.randint(), random.choice() 같은 함수에 영향을 줍니다.
* np.random.seed(): NumPy의 np.random 모듈의 난수 생성만 고정합니다. np.random.rand(), np.random.randn(), np.random.randint()<br>
같은 배열 기반 난수 함수에 영향을 줍니다.
* 서로 독립적임: random.seed(42)를 설정해도 np.random의 난수는 고정되지 않고, 반대로 np.random.seed(42)를 설정해도 내장 random 모듈의<br>
난수는 고정되지 않습니다. 두 모듈을 함께 쓴다면 둘 다 지정해야 합니다.

```python
import random
import numpy as np

random.seed(42)
np.random.seed(42)

print(random.random())       # 내장 random 고정
print(np.random.rand(3))     # numpy random 고정
```
