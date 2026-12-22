```
pandas 1.5.3에서 pd.cut()은 값의 크기(구간 폭) 기준, pd.qcut()은 데이터 개수(분위수) 
기준으로 연속형 데이터를 범주화합니다. 두 함수 모두 구간 경계와 이름을 labels로 지정할 수 있지만,
qcut()은 구간 경계 매개변수 이름이 bins가 아니라 q라는 점이 핵심입니다. 
[1] (https://zephyrus1111.tistory.com/409), [2] (https://m.blog.naver.com/PostView.naver?blogId=youji4ever&logNo=221671830297), 
[3] (https://wikidocs.net/216879), [4] (https://pandas.pydata.org/pandas-docs/version/1.5/reference/api/pandas.qcut.html)

1. pd.cut() 사용법 (bins, labels)

수치 범위 기준으로 나눌 때 씁니다. 기본 시그니처는 pd.cut(x, bins, labels=None, right=True, include_lowest=False, ...)입니다. 
[1] (https://m.blog.naver.com/PostView.naver?blogId=youji4ever&logNo=221671830297),
[2] (https://zephyrus1111.tistory.com/409), [3] (https://wikidocs.net/216879)
• bins 값 사용법
	• 정수 (int): 최솟값~최댓값을 해당 개수만큼 같은 간격으로 나눕니다 (예: bins=3).
	• 배열/리스트 (sequence): 경계값을 직접 지정합니다. N개의 경계면 구간은 N - 1개가 생깁니다 (예: [0, 40, 70, 100] → 3개 구간). 
	끝값 밖의 데이터는 NaN이 되므로 필요하면 -np.inf, np.inf를 넣습니다. 
	[1] (https://jsmak.tistory.com/entry/Pandas-%EA%B5%AC%EA%B0%84%ED%99%94-biningcut-qcut), [2] (https://wikidocs.net/216879), [3] (https://zephyrus1111.tistory.com/409)
• labels 값 사용법
	• 구간 개수와 같은 길이의 리스트/배열을 주면 구간 표기 대신 해당 이름으로 바꿉니다.
	• None(기본값)이면 (a, b] 같은 구간 문자열이 들어갑니다.
	• False를 주면 구간 이름 대신 0, 1, 2, ... 정수 코드를 반환합니다. [1] (https://zephyrus1111.tistory.com/409), 
	[2] (https://wikidocs.net/216879)
python
import numpy as np
import pandas as pd

s = pd.Series([10, 35, 45, 72, 95, 100])

# 1) 경계값 직접 지정 + labels
pd.cut(s, bins=[0, 40, 70, 100], labels=["하", "중", "상"])

# 2) 정수 등분 + 역순 라벨 (예: 점수 등급)
pd.cut(s, bins=3, labels=["C", "B", "A"])

# 3) 최솟값 포함(include_lowest=True)
pd.cut(s, bins=[10, 40, 70, 100], labels=["하", "중", "상"], include_lowest=True)
코드를 사용할 때는 주의가 필요합니다.
자세한 예시는 위키독스 pandas.cut 정리와 Pandas 구간화 정리(cut, qcut)에서도 확인할 수 있습니다. 
[1] (https://zephyrus1111.tistory.com/409), [2] (https://wikidocs.net/216879)

2. pd.qcut() 사용법 (q / labels)

분위수(각 구간의 데이터 개수 균등화) 기준으로 나눌 때 씁니다. pandas 1.5.3 기준 시그니처는 pd.qcut(x, q, labels=None, retbins=False, precision=3, duplicates='raise')입니다.
[1] (https://pandas.pydata.org/pandas-docs/version/1.5/reference/api/pandas.qcut.html), 
[2] (https://zephyrus1111.tistory.com/409), [3] (https://m.blog.naver.com/PostView.naver?blogId=youji4ever&logNo=221671830297), [4] (https://jsmak.tistory.com/entry/Pandas-%EA%B5%AC%EA%B0%84%ED%99%94-biningcut-qcut)
• bins 대신 q 사용
	• pd.qcut()에는 bins 매개변수가 없고 q를 사용합니다.
	• 정수 (int): 분위수 개수만큼 데이터를 비슷하게 나눠 담습니다 (예: q=4면 사분위).
	• 0~1 사이 비율 배열: 분위 경계를 직접 지정합니다 (예: q=[0, 0.25, 0.5, 0.75, 1.0]). 
	[1] (https://zephyrus1111.tistory.com/409), [2] (https://pandas.pydata.org/pandas-docs/version/1.5/reference/api/pandas.qcut.html)
• labels 값 사용법
	• cut()과 마찬가지로 구간 수와 같은 길이의 배열을 넘겨 이름을 지정합니다.
	• False를 넣으면 정수 구간 인덱스(0, 1, ...)만 반환하고, True를 넣으면 에러가 납니다. [1] (https://zephyrus1111.tistory.com/409), 
	[2] (https://wikidocs.net/216879), [3] (https://pandas.pydata.org/pandas-docs/version/1.5/reference/api/pandas.qcut.html)
python
s = pd.Series([10, 20, 30, 40, 50, 60, 70, 80])

# 1) 4분위 균등 분할 + labels
pd.qcut(s, q=4, labels=["Q1", "Q2", "Q3", "Q4"])

# 2) 분위 비율 배열 지정
pd.qcut(s, q=[0, 0.5, 1.0], labels=["하위50%", "상위50%"])

# 3) 정수 지표만 반환
pd.qcut(s, q=4, labels=False)
코드를 사용할 때는 주의가 필요합니다.
공식 스펙은 pandas 1.5.3 qcut 공식 문서를 참고하세요. 
[1] (https://pandas.pydata.org/pandas-docs/version/1.5/reference/api/pandas.qcut.html)

3. 자주 걸리는 함정

• pd.qcut(..., bins=...) 호출: TypeError가 나므로 q=로 바꿔야 합니다.
• labels 길이 불일치: bins가 [0, 50, 100](구간 2개)인데 labels를 3개 주면 ValueError가 발생합니다.
• 동일 값 몰림(qcut의 duplicates='raise'): 데이터가 한 값에 많이 몰려 경계가 겹치면 ValueError가 날 수 있으므로 duplicates='drop'을 검토합니다. 
[1] (https://wikidocs.net/216879), [2] (https://zephyrus1111.tistory.com/409), [3] (https://kongdols-room.tistory.com/175), [4] (https://pandas.pydata.org/pandas-docs/version/1.5/reference/api/pandas.qcut.html)
실제 적용할 컬럼의 값 분포나 원하는 등급 개수를 알려주시면, 경계값(bins/q)과 결측·중복 처리 옵션까지 맞춘 코드를 바로 짜드릴 수 있습니다.

```
