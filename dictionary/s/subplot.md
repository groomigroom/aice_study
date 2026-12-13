```
파이썬에서 subplot()은 주로 Matplotlib에서
한 화면(Figure)을 격자처럼 나누어 여러 개의 작은
그래프(Axes)를 배치할 때 쓰는 함수예요.
```
# 핵심 인자: (행, 열, 위치)

plt.subplot(nrows, ncols, index) 형태로 쓰며, index는 왼쪽 위부터 오른쪽·아래 순서로 1부터 시작해요.
* plt.subplot(2, 1, 1): 세로 2칸·가로 1칸 중 첫 번째(위) 영역 선택
* plt.subplot(2, 1, 2): 세로 2칸·가로 1칸 중 두 번째(아래) 영역 선택
* 한 자리 숫자 3개를 붙인 plt.subplot(211)처럼 쓸 수도 있지만, 9개 이하일 때만 직관적이에요.

# 사용 예시

```python
import matplotlib.pyplot as plt

plt.subplot(1, 2, 1)
plt.plot([1, 2, 3], [2, 4, 6])
plt.title("첫 번째")

plt.subplot(1, 2, 2)
plt.plot([1, 2, 3], [6, 4, 2])
plt.title("두 번째")

plt.tight_layout()
plt.show()
```

# 알아두면 좋은 차이점

* plt.subplot(): 호출할 때마다 해당 칸을 활성화(없으면 생성, 이미 있으면 덮어쓸 수 있음)하는 상태 기반 방식.
* plt.subplots(): fig, axes = plt.subplots(2, 2)처럼 전체 틀(Figure)과 축 배열(Axes)을 한꺼번에 만들어서, 여러 그래프를 제어할 때 더 깔끔해요.
* Pandas plot(subplots=True): 데이터프레임의 열마다 자동으로 나누어 그리는 옵션으로도 쓰여요. 
