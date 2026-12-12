파이썬에서 상자 그래프(Box plot, 박스 플롯·상자 수염 그림)는 수치 데이터의 분포, 퍼진 정도, 이상치(outlier)를 한눈에 보여주는 통계 시각화 그래프예요. [1] (https://wikidocs.net/206302), [2] (https://wikidocs.net/282420), [3] (https://rfriend.tistory.com/410)

핵심 구성 요소

• 상자(Box): 1사분위수(Q1, 하위 25%)부터 3사분위수(Q3, 상위 25%)까지의 구간을 뜻하며, 높이는 IQR(Q3 - Q1, 중앙 50% 범위)이에요. [1] (https://yhj9855.com/entry/%EC%8B%9C%EA%B0%81%ED%99%94-%ED%8C%8C%EC%9D%B4%EC%8D%AC-%EC%8B%9C%EA%B0%81%ED%99%94-%ED%99%9C%EC%9A%A9-Box-plot), [2] (https://wikidocs.net/282420), [3] (https://wikidocs.net/206302)
• 중앙값(Median, Q2): 상자 안의 선으로 표시되는 가운데 값이에요. [1] (https://wikidocs.net/206302), [2] (https://wikidocs.net/282420), [3] (https://yhj9855.com/entry/%EC%8B%9C%EA%B0%81%ED%99%94-%ED%8C%8C%EC%9D%B4%EC%8D%AC-%EC%8B%9C%EA%B0%81%ED%99%94-%ED%99%9C%EC%9A%A9-Box-plot)
• 수염(Whisker): 이상치를 제외한 범위에서 뻗어 나가는 선으로, 보통 Q1 - 1.5×IQR과 Q3 + 1.5×IQR 안쪽의 최솟값·최댓값을 잇습니다. [1] (https://labex.io/ko/tutorials/create-customized-boxplots-in-python-48589), [2] (https://www.youtube.com/watch?v=fpmXf4YKAPI), [3] (https://wikidocs.net/206302), [4] (https://wikidocs.net/282420)
• 이상치(Outlier): 수염 바깥에 떨어지는 극단값으로, 점 등으로 따로 표시해요. [1] (https://wikidocs.net/282420), [2] (https://yhj9855.com/entry/%EC%8B%9C%EA%B0%81%ED%99%94-%ED%8C%8C%EC%9D%B4%EC%8D%AC-%EC%8B%9C%EA%B0%81%ED%99%94-%ED%99%9C%EC%9A%A9-Box-plot), [3] (https://www.youtube.com/watch?v=fpmXf4YKAPI)

언제 쓰나?

• 여러 집단(예: 반별 점수, 요일별 결제액)의 분포와 치우침을 나란히 비교할 때
• 전처리 전에 이상치를 빠르게 찾아낼 때 [1] (https://www.youtube.com/watch?v=OJ7xi2ytn_A), [2] (https://www.youtube.com/watch?v=t3PvN5hSnh0), [3] (https://labex.io/ko/tutorials/create-customized-boxplots-in-python-48589), [4] (https://rfriend.tistory.com/410), [5] (https://yhj9855.com/entry/%EC%8B%9C%EA%B0%81%ED%99%94-%ED%8C%8C%EC%9D%B4%EC%8D%AC-%EC%8B%9C%EA%B0%81%ED%99%94-%ED%99%9C%EC%9A%A9-Box-plot)

파이썬에서 그리는 방법

• Matplotlib: plt.boxplot(data)
• Seaborn: sns.boxplot(data=df, x="그룹", y="값") (범주형 그룹 비교에 편함)
• Pandas: df.boxplot(column="값", by="그룹") [1] (https://analysisbugs.tistory.com/m/295), [2] (https://wikidocs.net/206302), [3] (https://wikidocs.net/282420), [4] (https://rfriend.tistory.com/410), [5] (https://yhj9855.com/entry/%EC%8B%9C%EA%B0%81%ED%99%94-%ED%8C%8C%EC%9D%B4%EC%8D%AC-%EC%8B%9C%EA%B0%81%ED%99%94-%ED%99%9C%EC%9A%A9-Box-plot)
python
import seaborn as sns
import matplotlib.pyplot as plt

tips = sns.load_dataset("tips")
sns.boxplot(data=tips, x="day", y="total_bill")
plt.show()
코드를 사용할 때는 주의가 필요합니다.
더 자세한 옵션이나 커스터마이징 예시는 상자 그림 (Box plot, Box-and-Whisker Plot)에서 확인할 수 있어요. [1] (https://rfriend.tistory.com/410)
