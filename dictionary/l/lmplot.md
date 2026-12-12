sns.lmplot()에서 line_kws는 그래프에 그려지는 회귀 직선(regression line)의 시각적 스타일을 세부적으로 설정하기 위한 매개변수입니다. [1] (https://jehyunlee.github.io/2022/06/06/Python-DS-103-snsreglmplot/), [2] (https://zephyrus1111.tistory.com/265)
이름의 kws는 keyword arguments의 약자이며, Matplotlib의 plt.plot() 함수로 전달할 추가 옵션들을 딕셔너리(dict) 형태로 묶어서 넘겨줄 때 사용합니다. [1] (https://blog.naver.com/rhkd4129/222777696348)

주요 활용 방법 및 옵션

line_kws={'옵션명': 값} 형태로 작성하여 직선의 두께, 스타일, 투명도 등을 조절할 수 있습니다. [1] (https://jehyunlee.github.io/2022/06/06/Python-DS-103-snsreglmplot/)
• 선 두께 (lw 또는 linewidth). 회귀선의 굵기를 숫자로 지정합니다.
• 선 스타일 (ls 또는 linestyle). 실선('-'), 파선('--'), 점선(':'), 1점 쇄선('-.') 등으로 선의 모양을 바꿉니다.
• 투명도 (alpha). 0(완전 투명)에서 1(완전 불투명) 사이의 소수로 선의 투명도를 조절합니다.
• 선 색상 (color). 특정 색상을 지정할 수 있으나, lmplot 자체의 color나 palette 옵션과 충돌할 수 있어 주의가 필요합니다. [1] (https://stackoverflow.com/questions/53257382/what-do-scatter-kws-and-line-kws-do-in-seaborn-lmplot), [2] (https://jehyunlee.github.io/2022/06/06/Python-DS-103-snsreglmplot/)

사용 예시 코드

python
import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")

# 회귀선을 두께 3의 빨간색 점선으로 표시하고 투명도를 0.7로 설정
sns.lmplot(
    data=tips, 
    x="total_bill", 
    y="tip",
    line_kws={"lw": 3, "ls": "--", "color": "red", "alpha": 0.7}
)

plt.show()
코드를 사용할 때는 주의가 필요합니다.

참고: scatter_kws와의 차이

• line_kws. 그래프의 선(회귀선) 스타일을 제어합니다.
• scatter_kws. 그래프의 점(산점도 마커) 크기(s), 투명도(alpha), 테두리 색상(edgecolor) 등의 스타일을 제어할 때 동일한 방식(딕셔너리 형태)으로 사용합니다. [1] (https://jehyunlee.github.io/2022/06/06/Python-DS-103-snsreglmplot/), [2] (https://stackoverflow.com/questions/53257382/what-do-scatter-kws-and-line-kws-do-in-seaborn-lmplot), [3] (https://blog.naver.com/rhkd4129/222777696348)


sns.lmplot()의 회귀선은 두 변수(x, y) 사이의 선형 추세를 가장 잘 요약하는 직선으로, 내부적으로 regplot()을 호출해 산점도 위에 함께 그려집니다. [1] (https://zephyrus1111.tistory.com/265), [2] (https://jehyunlee.github.io/2022/06/06/Python-DS-103-snsreglmplot/), [3] (https://www.youtube.com/watch?v=dZml0Q8Lxl0&t=8), [4] (https://text.ibetter.kr/seaborn/part-02-%EB%8B%A4%EC%96%91%ED%95%9C-%EC%B0%A8%ED%8A%B8/04%EC%9E%A5-%ED%9A%8C%EA%B7%80-%EC%B0%A8%ED%8A%B8/01-lmplot%EA%B3%BC-regplot)

핵심 의미

• 추세 요약: 데이터 점들 전체의 패턴을 한 줄로 나타낸 직선이며, 기본적으로 점들과의 오차(거리)가 최소화되도록 맞춰집니다. [1] (https://text.ibetter.kr/seaborn/part-02-%EB%8B%A4%EC%96%91%ED%95%9C-%EC%B0%A8%ED%8A%B8/04%EC%9E%A5-%ED%9A%8C%EA%B7%80-%EC%B0%A8%ED%8A%B8/01-lmplot%EA%B3%BC-regplot)
• 관계의 방향: 오른쪽으로 올라가면 양의 관계, 내려가면 음의 관계를 뜻합니다. [1] (https://text.ibetter.kr/seaborn/part-02-%EB%8B%A4%EC%96%91%ED%95%9C-%EC%B0%A8%ED%8A%B8/04%EC%9E%A5-%ED%9A%8C%EA%B7%80-%EC%B0%A8%ED%8A%B8/01-lmplot%EA%B3%BC-regplot)
• 신뢰구간(음영): 선 주변의 반투명 영역은 추세선 추정치의 불확실성(기본 95% 신뢰구간)을 보여줍니다. 표본이 적거나 흩어짐이 클수록 넓어집니다. [1] (https://text.ibetter.kr/seaborn/part-02-%EB%8B%A4%EC%96%91%ED%95%9C-%EC%B0%A8%ED%8A%B8/04%EC%9E%A5-%ED%9A%8C%EA%B7%80-%EC%B0%A8%ED%8A%B8/01-lmplot%EA%B3%BC-regplot)

해석할 때 꼭 볼 점

• 분포와 이상치 확인: 요약통계나 회귀선이 비슷해 보여도 실제 점 분포나 극단값(아웃라이어)이 다를 수 있으므로(예: 앤스콤 콰르텟) 반드시 산점도와 함께 봐야 합니다.
• 그룹별 비교: hue, col, row를 쓰면 범주마다 따로 추세선을 그어 집단 간 기울기 차이를 비교할 수 있습니다.
• 옵션 제어: fit_reg=False로 회귀선을 끄거나, scatter=False로 선만 남길 수 있고, line_kws로 선 스타일을 바꿀 수 있습니다. [1] (https://m.blog.naver.com/youji4ever/221799742751), [2] (https://www.youtube.com/watch?v=8FZI3NhQk9Q), [3] (https://www.youtube.com/watch?v=UMOtNeFEjaE&t=455), [4] (https://www.youtube.com/watch?v=k_4SB4w8I8Q&t=116), [5] (https://sy-log.tistory.com/entry/seaborn-%EC%82%B0%EC%A0%90%EB%8F%84%EC%97%90-%ED%9A%8C%EA%B7%80%EC%84%A0-%ED%9A%8C%EA%B7%80%EC%8B%9D-%EC%B6%94%EA%B0%80%ED%95%98%EA%B8%B0-snslmplot-snsregplot), [6] (https://zephyrus1111.tistory.com/265), [7] (https://www.youtube.com/watch?v=dZml0Q8Lxl0&t=8)
더 자세한 옵션이나 예시는 Seaborn lmplot 정리 글에서 확인할 수 있습니다. [1] (https://zephyrus1111.tistory.com/265)
