```
파이썬 Matplotlib에서 axvline은 지정한 x축 위치에 수직선(세로선)을 그리는 함수예요
(ax + vertical + line). 기준선, 임계값, 이벤트 시점 등을 그래프에서 한눈에 강조할 때 자주 씁니다.
```

# 기본 문법과 주요 인자

```python
plt.axvline(x=0, ymin=0, ymax=1, color="red", linestyle="--", linewidth=1.5)
```
* x: 수직선을 그을 x축 데이터 좌표 (기본값 0).
* ymin, ymax: 그래프 세로 길이를 기준으로 한 상대 비율 (0은 아래쪽 끝, 1은 위쪽 끝, 기본값 0 ~ 1). y축 데이터 값이 아니라 비율이라는 점이 포인트예요.
* 스타일 인자: color(c), linestyle(ls), linewidth(lw), label 등을 함께 쓸 수 있어요.

# 사용 예시

```python
import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 25, 40, 50]

plt.plot(x, y, label="데이터")
plt.axvline(
    x=3,
    ymin=0.1,
    ymax=0.9,
    color="r",
    linestyle="--",
    linewidth=2,
    label="기준점(x=3)",
)
plt.legend()
plt.show()
```

# 비슷한 함수와 차이점

* axhline: 지정한 y축 위치에 수평선(가로선)을 그립니다 (xmin, xmax는 0~1 비율).
* vlines: 수직선의 시작과 끝을 0~1 비율이 아니라 y축 실제 데이터 좌표(ymin, ymax)로 지정해서 그립니다.
