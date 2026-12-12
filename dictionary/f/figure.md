plt.figure()는 그래프가 담기는 최상위 창(도화지·액자)인 Figure 객체를 새로 만들고, 이를 현재 활성화된 그림으로 지정하는 함수입니다. 실제 선·막대 같은 데이터는 Figure 자체가 아니라 그 안에 들어가는 Axes(축·플롯 영역)에 그려집니다. [1] (https://blog.naver.com/icbanq/222973804100?viewType=pc), [2] (https://compmath.korea.ac.kr/python/Visualization.html), [3] (https://docs.kanaries.net/ko/topics/Matplotlib/pyplot-figure), [4] (https://dataengineerstudy.tistory.com/33), [5] (https://velog.io/@regista/Matplotlib%EC%97%90%EC%84%9C-Figure%EC%99%80-Axes-%EC%9D%B4%ED%95%B4%ED%95%98%EA%B8%B0-Basic)

핵심 역할

• 새 도화지 생성: 호출할 때마다 새 Figure 인스턴스를 만들고, 이미 만든 번호나 이름을 넘기면 해당 창을 다시 선택해 이어서 편집할 수 있습니다.
• 전체 그림 속성 제어: 창 크기, 해상도, 배경색 등 그래프 바깥쪽(컨테이너) 설정을 다룹니다.
• 여러 창 분리: 한 번에 독립된 그래프 창 여러 개를 띄우거나 관리할 때 기준이 됩니다. [1] (https://kongdols-room.tistory.com/99), [2] (https://ctkim.tistory.com/entry/Matplotlib-%EA%B0%95%EC%A2%8C-%E2%80%93-4-Matplotlib%EC%9D%98-Figure%EC%99%80-Subplot-%EC%9D%B4%ED%95%B4%ED%95%98%EA%B8%B0-%EB%B3%B5%EC%9E%A1%ED%95%9C-%EA%B7%B8%EB%9E%98%ED%94%84-%EA%B5%AC%EC%84%B1%ED%95%98%EA%B8%B0), [3] (https://lifelong-education-dr-kim.tistory.com/entry/Matplotlib-%EB%AA%A8%EB%93%88%EC%9D%B8-pyplot%EC%9D%98-%EA%B8%B0%EB%B3%B8-%ED%95%A8%EC%88%98-figure%EC%9D%98-%EC%82%AC%EC%9A%A9), [4] (https://blog.naver.com/icbanq/222973804100?viewType=pc), [5] (https://compmath.korea.ac.kr/python/Visualization.html), [6] (https://docs.kanaries.net/ko/topics/Matplotlib/pyplot-figure)

자주 쓰는 인자

• figsize=(가로, 세로): 인치(inch) 단위 크기
• dpi: 해상도(기본값 100)
• num: 그림 번호 또는 식별 이름
• facecolor, edgecolor, frameon: 배경색, 테두리 색, 테두리 표시 여부 [1] (https://compmath.korea.ac.kr/python/Visualization.html), [2] (https://kongdols-room.tistory.com/99), [3] (https://lifelong-education-dr-kim.tistory.com/entry/Matplotlib-%EB%AA%A8%EB%93%88%EC%9D%B8-pyplot%EC%9D%98-%EA%B8%B0%EB%B3%B8-%ED%95%A8%EC%88%98-figure%EC%9D%98-%EC%82%AC%EC%9A%A9)

사용 예시

python
import matplotlib.pyplot as plt

# 1. 빈 Figure만 만들고 서브플롯을 직접 추가하는 방식
fig = plt.figure(figsize=(8, 4), dpi=120)
ax = fig.add_subplot(1, 1, 1)
ax.plot([1, 2, 3], [2, 4, 1])

# 2. 실무에서 Figure와 Axes를 한 번에 만들 때
fig, ax = plt.subplots(figsize=(8, 4))
ax.plot([1, 2, 3], [2, 4, 1])
코드를 사용할 때는 주의가 필요합니다.

Figure vs Axes (비슷하게 헷갈리는 개념)

• Figure: 전체 창·액자·스케치북(제목, 범례, 컬러바, 여러 Axes를 담는 컨테이너)
• Axes: 실제 데이터가 그려지는 좌표 공간(1개의 Figure 안에 여러 개 배치 가능) [1] (https://recipesds.tistory.com/entry/Matplotlib%EC%9D%98-Figure%EC%99%80-Axes%EC%9D%98-%EC%9D%98%EB%AF%B8-%EC%83%81%EC%8B%9D), [2] (https://blog.naver.com/icbanq/222973804100?viewType=pc), [3] (https://compmath.korea.ac.kr/python/Visualization.html), [4] (https://dataengineerstudy.tistory.com/33), [5] (https://velog.io/@regista/Matplotlib%EC%97%90%EC%84%9C-Figure%EC%99%80-Axes-%EC%9D%B4%ED%95%B4%ED%95%98%EA%B8%B0-Basic)
더 자세한 속성이나 레이아웃 구성은 Matplotlib의 Figure와 Axes의 의미 (Tistory)나 pyplot의 기본 함수 figure() 사용법 (Tistory)에서 확인할 수 있습니다. [1] (https://recipesds.tistory.com/entry/Matplotlib%EC%9D%98-Figure%EC%99%80-Axes%EC%9D%98-%EC%9D%98%EB%AF%B8-%EC%83%81%EC%8B%9D), [2] (https://lifelong-education-dr-kim.tistory.com/entry/Matplotlib-%EB%AA%A8%EB%93%88%EC%9D%B8-pyplot%EC%9D%98-%EA%B8%B0%EB%B3%B8-%ED%95%A8%EC%88%98-figure%EC%9D%98-%EC%82%AC%EC%9A%A9)
