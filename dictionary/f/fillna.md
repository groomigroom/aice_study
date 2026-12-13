# fillna(method='bfill')

파이썬 pandas에서 fillna(method='bfill')은 결측치(NaN)를 그 뒤에 오는(아래쪽/다음 행의) 유효한 값으로 채우는 방식입니다. bfill은 backward fill의 줄임말입니다. [1] (https://wikidocs.net/153209), [2] (https://wikidocs.net/348159), [3] (https://dong8ee.tistory.com/61), [4] (https://kkw-da.tistory.com/entry/pythonpandas-%ED%8C%90%EB%8B%A4%EC%8A%A4pandas-%ED%99%9C%EC%9A%A9%ED%95%9C-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%A0%84%EC%B2%98%EB%A6%AC3), [5] (https://velog.io/@edwinjungwoo/.fillnamethod-ffillbfill)

동작 예시

기본값(axis=0, 행 방향) 기준으로는 결측치 바로 아래 값부터 끌어와 채웁니다. [1] (https://trading-for-chicken.tistory.com/76), [2] (https://dong8ee.tistory.com/61), [3] (https://wikidocs.net/153209)
• [10, NaN, 30, NaN] → [10, 30, 30, NaN]
• 맨 마지막 값이 결측치라면 뒤에 채울 값이 없으므로 그대로 NaN으로 남습니다. [1] (https://dong8ee.tistory.com/61)

알아둘 점

• 동일 의미 옵션: 'backfill'과 같은 역할입니다.
• 반대 개념: method='ffill'(또는 'pad')은 이전(위쪽) 값으로 채웁니다.
• 권장 문법: 최신 pandas에서는 fillna(method='bfill') 대신 df.bfill() / s.bfill()처럼 메서드를 직접 호출하는 방식이 권장됩니다.
• 옵션 활용: axis=1로 열 방향 적용, limit=1로 채울 개수 제한, inplace=True로 원본 수정 등을 지정할 수 있습니다. [1] (https://www.inflearn.com/community/questions/1420852/%EA%B2%B0%EC%B8%A1%EC%B9%98-%EC%B2%98%EB%A6%AC-fillna-method-x27-bfill-x27-%EC%A7%88%EB%AC%B8%EC%9E%85%EB%8B%88%EB%8B%A4?srsltid=AY6E960acyL8wBCyi7SWdkYBG7duBGpwQEZWKc8e6skWnMen2r8LpNkg), [2] (https://bobo12.tistory.com/m/419), [3] (https://wikidocs.net/348159), [4] (https://wikidocs.net/153209), [5] (https://dong8ee.tistory.com/61), [6] (https://trading-for-chicken.tistory.com/76)
자세한 옵션과 예시는 위키독스 Pandas 결측값 변경 정리에서 확인할 수 있습니다. [1] (https://wikidocs.net/153209)
