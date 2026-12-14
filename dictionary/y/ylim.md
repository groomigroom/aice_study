파이썬에서 ylim()은 데이터 시각화 라이브러리인 matplotlib에서 그래프의 Y축 표시 범위(최솟값과 최댓값)를 지정하거나 현재 설정된 범위를 반환하는 함수입니다. 이름 자체는 Y-axis limit(Y축 한계/제한)의 줄임말입니다. [1] (https://cosmosproject.tistory.com/433), [2] (https://wikidocs.net/92082), [3] (https://jbluke.tistory.com/551), [4] (https://velog.io/@joome70691/Matplotlib-basic)

주요 사용법

• 범위 지정하기. plt.ylim(최솟값, 최댓값) 또는 plt.ylim([최솟값, 최댓값]) 형태로 작성하여 Y축이 보여줄 구간을 제한합니다.
• 한쪽 범위만 지정하기. plt.ylim(bottom=0)이나 plt.ylim(top=100)처럼 최솟값(bottom) 또는 최댓값(top) 중 하나만 고정하고 나머지는 데이터에 맞게 자동으로 두게 할 수 있습니다.
• 현재 범위 확인하기. 괄호 안에 아무 값도 넣지 않고 plt.ylim()만 호출하면 현재 설정된 Y축의 (최솟값, 최댓값) 튜플을 반환합니다.
• 객체지향 방식. 여러 그래프(subplots)를 다룰 때는 ax.set_ylim(최솟값, 최댓값) 형태로 사용합니다. [1] (https://m.blog.naver.com/saftyzon/222381678628), [2] (https://mcando.tistory.com/56), [3] (https://wikidocs.net/92082), [4] (https://cosmosproject.tistory.com/433), [5] (https://velog.io/@joome70691/Matplotlib-basic)

간단한 예시

python
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [10, 20, 30])
plt.ylim(0, 50)  # Y축의 범위를 0부터 50까지로 설정
plt.show()
코드를 사용할 때는 주의가 필요합니다.
데이터의 특정 구간을 확대해서 보거나, 여러 그래프의 Y축 기준을 동일하게 맞춰 비교할 때 자주 활용됩니다. [1] (https://wikidocs.net/206364), [2] (https://workauto.tistory.com/entry/%ED%8C%8C%EC%9D%B4%EC%8D%AC-matplotlibpyplotylim-%ED%95%A8%EC%88%98-%ED%99%9C%EC%9A%A9%ED%95%98%EA%B8%B0)
혹시 현재 작업 중인 그래프 코드나 원하는 Y축 조건(예: 여백 추가, 눈금 간격 조절, 여러 그래프 축 통일 등)을 알려주시면 그에 맞는 설정 방법을 바로 안내해 드릴 수 있습니다.
