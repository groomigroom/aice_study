파이썬 Matplotlib에서 axvline은 지정한 x축 위치에 수직선(세로선)을 그리는 함수예요 (ax + vertical + line). 기준선, 임계값, 이벤트 시점 등을 그래프에서 한눈에 강조할 때 자주 씁니다. [1] (https://wikidocs.net/92094), [2] (https://financedata.github.io/posts/matplotlib_hline_and_vline.html), [3] (https://kr.matplotlib.net/stable/api/_as_gen/matplotlib.axes.Axes.axvline.html), [4] (https://workauto.tistory.com/entry/%ED%8C%8C%EC%9D%B4%EC%8D%AC-matplotlibpyplotaxvline-%ED%95%A8%EC%88%98-%ED%99%9C%EC%9A%A9%ED%95%98%EA%B8%B0)

기본 문법과 주요 인자

python
plt.axvline(x=0, ymin=0, ymax=1, color="red", linestyle="--", linewidth=1.5)
코드를 사용할 때는 주의가 필요합니다.
• x: 수직선을 그을 x축 데이터 좌표 (기본값 0).
• ymin, ymax: 그래프 세로 길이를 기준으로 한 상대 비율 (0은 아래쪽 끝, 1은 위쪽 끝, 기본값 0 ~ 1). y축 데이터 값이 아니라 비율이라는 점이 포인트예요.
• 스타일 인자: color(c), linestyle(ls), linewidth(lw), label 등을 함께 쓸 수 있어요. [1] (https://blog.naver.com/yigi/222359633748?viewType=pc), [2] (https://freshrimpsushi.github.io/ko/posts/3195/), [3] (https://financedata.github.io/posts/matplotlib_hline_and_vline.html), [4] (https://kr.matplotlib.net/stable/api/_as_gen/matplotlib.axes.Axes.axvline.html)

사용 예시

python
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
코드를 사용할 때는 주의가 필요합니다.

비슷한 함수와 차이점

• axhline: 지정한 y축 위치에 수평선(가로선)을 그립니다 (xmin, xmax는 0~1 비율).
• vlines: 수직선의 시작과 끝을 0~1 비율이 아니라 y축 실제 데이터 좌표(ymin, ymax)로 지정해서 그립니다. [1] (https://rfriend.tistory.com/692), [2] (https://wikidocs.net/92094), [3] (https://blog.naver.com/yigi/222359633748?viewType=pc), [4] (https://lifelong-education-dr-kim.tistory.com/entry/%ED%8C%8C%EC%9D%B4%EC%8D%AC-matplotlibpyplot-%EB%AA%A8%EB%93%88%EB%A1%9C-%EC%88%98%EC%A7%81%EC%84%A0%EA%B3%BC-%EC%88%98%ED%8F%89%EC%84%A0-%EA%B7%B8%EB%A6%AC%EA%B8%B0)
더 자세한 예제는 Wikidocs Matplotlib 튜토리얼이나 Matplotlib 공식 문서에서도 확인할 수 있어요. [1] (https://kr.matplotlib.net/stable/api/_as_gen/matplotlib.axes.Axes.axvline.html), [2] (https://wikidocs.net/92094)
어떤 그래프에 수직선을 추가하려는지 알려주시면:
• 데이터 종류 (시계열, 분포도, 상자 그림 등)
• 강조하고 싶은 기준 값이나 목적 (평균선, 이상치 경계, 특정 날짜 등)
에 맞춰 바로 쓸 수 있는 코드를 만들어 드릴게요.
