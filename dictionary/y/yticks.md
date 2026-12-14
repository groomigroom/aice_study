파이썬의 시각화 라이브러리인 matplotlib.pyplot에서 yticks()는 그래프의 y축(세로축) 눈금(tick) 위치와 눈금에 표시될 이름(레이블)을 설정하거나 가져오는 함수입니다. [1] (https://wikidocs.net/92089), [2] (https://workauto.tistory.com/entry/%ED%8C%8C%EC%9D%B4%EC%8D%AC-matplotlibpyplotyticks-%ED%95%A8%EC%88%98-%ED%99%9C%EC%9A%A9%ED%95%98%EA%B8%B0)

주요 사용법

python
import matplotlib.pyplot as plt

plt.plot([1, 2, 3], [10, 20, 30])

# 1. y축 눈금의 위치만 직접 지정하기
plt.yticks([10, 20, 30])

# 2. 눈금의 위치와 표시될 텍스트(레이블) 함께 바꾸기
plt.yticks([10, 20, 30], ['낮음', '보통', '높음'])

# 3. y축 눈금 없애기 (빈 리스트 전달)
plt.yticks([])

# 4. 눈금 글자 스타일 꾸미기 (크기, 색상, 회전 각도 등)
plt.yticks(fontsize=12, color='blue', rotation=45)

plt.show()
코드를 사용할 때는 주의가 필요합니다.

핵심 요약

• 눈금(Tick)이란? 그래프 축에 간격을 구분하기 위해 표시하는 작은 선과 그 옆의 숫자(또는 문자)를 말합니다.
• 첫 번째 인자 (ticks): 눈금을 표시할 실제 y좌표 값들의 리스트를 넣습니다.
• 두 번째 인자 (labels): 첫 번째 인자로 지정한 위치에 대신 보여줄 문자열 리스트를 넣습니다. (개수가 같아야 합니다.)
• 관련 함수: x축(가로축) 눈금을 설정할 때는 똑같은 방식으로 plt.xticks()를 사용합니다. [1] (https://translate.google.com/translate?u=https://www.quora.com/What-are-xticks-and-yticks-in-Python-pyplot&hl=ko&sl=en&tl=ko&client=sge), [2] (https://cosmosproject.tistory.com/428), [3] (https://www.youtube.com/watch?v=5psoDztexlI&t=12), [4] (https://jimmy-ai.tistory.com/17), [5] (https://wikidocs.net/92089)
혹시 지금 그래프를 그리면서 에러가 나거나 원하는 모양대로 눈금이 안 바뀌는 코드가 있다면 공유해 주시겠어요? 상황에 딱 맞게 수정해 드릴 수 있습니다.
