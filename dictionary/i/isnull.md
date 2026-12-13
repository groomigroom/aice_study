```
파이썬 pandas에서 isnull()은 데이터(Series나 DataFrame)
안에 결측치(빈 값)가 있는지 확인하는 메서드예요. 값이 비어 있으면
True, 정상적인 값이 있으면 False를 반환합니다.
```

# 핵심 특징

* 결측치 판별: None, np.nan, pd.NA, NaT 같은 누락된 값을 True로 표시하고, 일반 값이나 빈 문자열(""), 0 등은 False로 표시해요.
* 같은 기능의 함수: isna()와 완전히 똑같이 동작하는 별칭(alias)이에요. 반대 결과를 원할 때는 notnull()이나 notna()를 씁니다.

# 자주 쓰는 활용법

* 위치 확인: df.isnull()로 각 칸이 결측치인지 불리언(True/False) 형태로 봅니다.
* 개수 세기: True가 1, False가 0으로 계산되는 점을 이용해 df.isnull().sum()으로 열별 결측치 개수를 구합니다.<br>
(행별 개수는 df.isnull().sum(axis=1))
