plt.pie()에서 autopct='%.1f%%'는 각 부채꼴(조각)의 비율을 소수점 첫째 자리까지 반올림한 뒤 뒤에 % 기호를 붙여 표시하라는 뜻입니다. [1] (https://wikidocs.net/92114), [2] (https://thebook.io/007029/0142/), [3] (https://www.reddit.com/r/learnpython/comments/gq7jot/autopct_in_matplotlibpyplot/?tl=ko)

조각별 의미

• autopct: 각 영역의 비율을 자동 계산해 표시할 서식을 정하는 옵션입니다.
• %: 서식 지정자(포매팅)의 시작을 알립니다.
• .1f: 실수(float)를 소수점 아래 1자리까지 반올림해 출력합니다.
• %%: 포매팅 문법에서 %는 특별 기호라, 실제 문자 % 하나를 출력하기 위해 두 번 겹쳐 씁니다. [1] (https://www.codeit.kr/community/questions/UXVlc3Rpb246NjAzOGRmMjYwNmNmMjU2ZTk2Njk3OGY1), [2] (https://cosmosproject.tistory.com/435), [3] (https://thebook.io/007029/0142/), [4] (https://www.reddit.com/r/learnpython/comments/gq7jot/autopct_in_matplotlibpyplot/?tl=ko)
예를 들어 비율이 34.256이면 차트 안에 34.3%처럼 표시됩니다. [1] (https://wikidocs.net/92114), [2] (https://thebook.io/007029/0142/), [3] (https://www.reddit.com/r/learnpython/comments/gq7jot/autopct_in_matplotlibpyplot/?tl=ko)

자주 쓰는 변형 예시

• '%.0f%%': 정수 퍼센트 (34%)
• '%.2f%%': 소수점 둘째 자리 퍼센트 (34.26%)
• '%.1f': % 기호 없이 숫자만 (34.3) [1] (https://benn.tistory.com/36), [2] (https://cosmosproject.tistory.com/435)
python
import matplotlib.pyplot as plt

ratio = [34, 32, 16, 18]
labels = ['Apple', 'Banana', 'Melon', 'Grapes']

plt.pie(ratio, labels=labels, autopct='%.1f%%')
plt.show()
코드를 사용할 때는 주의가 필요합니다.
더 자세한 옵션은 위키독스 파이 그래프 문서나 matplotlib 파이 차트 정리에서 함께 볼 수 있습니다. [1] (https://wikidocs.net/206299), [2] (https://benn.tistory.com/36)
