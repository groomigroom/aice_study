파이썬 pandas에서 isnull()은 데이터(Series나 DataFrame) 안에 결측치(빈 값)가 있는지 확인하는 메서드예요. 값이 비어 있으면 True, 정상적인 값이 있으면 False를 반환합니다. [1] (https://wikidocs.net/307241), [2] (https://rfriend.tistory.com/260), [3] (https://m.blog.naver.com/kunyoung90/222089939134), [4] (https://dacon.io/forum/403466), [5] (https://star7sss.tistory.com/883)

핵심 특징

• 결측치 판별: None, np.nan, pd.NA, NaT 같은 누락된 값을 True로 표시하고, 일반 값이나 빈 문자열(""), 0 등은 False로 표시해요.
• 같은 기능의 함수: isna()와 완전히 똑같이 동작하는 별칭(alias)이에요. 반대 결과를 원할 때는 notnull()이나 notna()를 씁니다. [1] (https://start-learn.tistory.com/20), [2] (https://wikidocs.net/153206), [3] (https://velog.io/@ddoy_eon/PythonPandas-%EA%B2%B0%EC%B8%A1%EA%B0%92-%EC%A4%91%EB%B3%B5%EA%B0%92-%EC%B2%98%EB%A6%AC), [4] (https://rfriend.tistory.com/260)

자주 쓰는 활용법

• 위치 확인: df.isnull()로 각 칸이 결측치인지 불리언(True/False) 형태로 봅니다.
• 개수 세기: True가 1, False가 0으로 계산되는 점을 이용해 df.isnull().sum()으로 열별 결측치 개수를 구합니다. (행별 개수는 df.isnull().sum(axis=1)) [1] (https://stat-thon.tistory.com/32), [2] (https://wikidocs.net/307241), [3] (https://carpe08.tistory.com/161)
더 자세한 사용 예시는 carpe08 블로그의 결측치 확인 정리나 velog의 결측값 처리 글에서도 확인할 수 있어요. [1] (https://velog.io/@ddoy_eon/PythonPandas-%EA%B2%B0%EC%B8%A1%EA%B0%92-%EC%A4%91%EB%B3%B5%EA%B0%92-%EC%B2%98%EB%A6%AC), [2] (https://carpe08.tistory.com/161)
원하는 목적에 맞춰 더 자세히 알려드릴게요. 어떤 부분이 궁금하신가요?
실제 예제 코드와 출력 결과결측치를 채우거나 지우는 후속 처리(fillna, dropna)isna(), notnull() 등 비슷한 함수와의 차이
