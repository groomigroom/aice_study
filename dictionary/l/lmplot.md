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
