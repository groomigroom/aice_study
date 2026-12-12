파이썬 pandas에서 aggfunc는 aggregate function(집계 함수)의 줄임말로, 데이터를 그룹으로 묶을 때 각 그룹의 값을 어떤 방식으로 계산해 요약할지 정하는 옵션이에요. 주로 pd.pivot_table()이나 pd.crosstab()에서 사용합니다. [1] (https://temporubato108.tistory.com/31), [2] (https://wikidocs.net/216695), [3] (https://wewegh.tistory.com/41), [4] (https://youarewhoyouhire.tistory.com/78), [5] (https://velog.io/@dhwjdals123/Pandas-%ED%94%BC%EB%B2%97-%ED%85%8C%EC%9D%B4%EB%B8%94-aggfunc)

핵심 역할과 기본값

• 역할: 같은 그룹(행·열 조합)에 여러 값이 모였을 때 평균, 합계, 개수, 최댓값·최솟값 등으로 하나로 합치는 기준을 지정해요.
• 기본값: pd.pivot_table()에서는 기본으로 'mean'(평균)이 적용되고, pd.crosstab()에서는 'count'(개수)가 기본값이에요. [1] (https://nasena.tistory.com/102), [2] (https://www.youtube.com/watch?v=wUE1cKRPdPk&t=6), [3] (https://leafht.tistory.com/44), [4] (https://temporubato108.tistory.com/31), [5] (https://wikidocs.net/216695), [6] (https://velog.io/@dhwjdals123/Pandas-%ED%94%BC%EB%B2%97-%ED%85%8C%EC%9D%B4%EB%B8%94-aggfunc)

자주 쓰는 활용 방식

• 문자열/함수 지정: 'mean', 'sum', 'count', 'min', 'max', 'median', 'std' 같은 집계 함수 이름을 넣을 수 있어요.
• 여러 함수 동시에 적용: aggfunc=['mean', 'sum', 'max']처럼 리스트로 넘기면 한 번에 여러 통계를 계산할 수 있어요.
• 사용자 정의 함수 적용: 직접 만든 함수나 lambda 식을 넣어 원하는 계산 규칙을 적용할 수도 있어요.
• 비슷한 개념: groupby() 뒤에 쓰는 .agg()와 비슷한 집계 역할을 하며, aggfunc는 피벗 테이블이나 교차표에서 집계 방식을 지정하는 인자 이름이에요. [1] (https://wikidocs.net/216695), [2] (https://temporubato108.tistory.com/31), [3] (https://m.blog.naver.com/rackhunson/222324554378), [4] (https://kimpanda.tistory.com/292), [5] (https://www.youtube.com/watch?v=wUE1cKRPdPk&t=6), [6] (https://wewegh.tistory.com/41), [7] (https://velog.io/@dhwjdals123/Pandas-%ED%94%BC%EB%B2%97-%ED%85%8C%EC%9D%B4%EB%B8%94-aggfunc)
더 자세한 사용 예시나 groupby().agg()와의 차이가 궁금하다면 pandas pivot_table()에서 aggfunc 사용법이나 pandas agg 함수 개념 정립 글도 참고해 보세요. [1] (https://kimpanda.tistory.com/292), [2] (https://temporubato108.tistory.com/31)
원하시는 활용 예시 코드나 특정 함수(mean, sum, 사용자 정의 함수 등) 적용법을 알려드릴까요? 어떤 상황의 데이터인지 말씀해 주시면 맞춰서 예시를 만들어 드릴게요.
