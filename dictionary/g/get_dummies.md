# pd.get_dummies(df['class'])
pd.get_dummies(df['class'])는 데이터프레임 df의 class 컬럼에 있는 범주형 값을 고유한 값마다 별도의 열(더미 변수)로 나누고, 해당하면 1(또는 True), 아니면 0(또는 False)으로 표시하는 원-핫 인코딩 코드예요. [1] (https://mizykk.tistory.com/13), [2] (https://docs.kanaries.net/ko/topics/Pandas/pandas-get-dummies-python), [3] (https://jimmy-ai.tistory.com/263)

예시

df['class']에 'A', 'B', 'C'가 들어 있다면 대략 이런 표가 만들어집니다.

class        →        A        B        C
A                1        0        0
B                0        1        0
C                0        0        1


꼭 알아둘 점

• 원본 df는 안 바뀜: 결과만 새 DataFrame으로 반환하므로, 원본에 합치려면 pd.concat([df, pd.get_dummies(df['class'])], axis=1)처럼 이어 붙여야 해요. [1] (https://lucian-blog.tistory.com/49), [2] (https://jimmy-ai.tistory.com/263)
• 자주 쓰는 옵션
        • prefix='class': 열 이름 앞에 접두사를 붙여 구분하기 쉽게 함
        • drop_first=True: 다중공선성을 피하려고 첫 번째 범주 열을 뺌
        • dtype=int: 최신 pandas에서 불리언(True/False) 대신 0/1 정수로 맞추고 싶을 때 사용 [1] (https://ploradoaa.tistory.com/79), [2] (https://coduking.tistory.com/entry/%EC%9B%90-%ED%95%AB-%EC%9D%B8%EC%BD%94%EB%94%A9-pdgetdummies-vs-OneHotEncoder), [3] (https://mizykk.tistory.com/13), [4] (https://jimmy-ai.tistory.com/263)
• 모델링 주의점: train/test에 등장하는 범주가 다를 수 있으면 pd.get_dummies 대신 scikit-learn의 OneHotEncoder를 쓰는 편이 안전해요. [1] (https://coduking.tistory.com/entry/%EC%9B%90-%ED%95%AB-%EC%9D%B8%EC%BD%94%EB%94%A9-pdgetdummies-vs-OneHotEncoder), [2] (https://ploradoaa.tistory.com/79)
자세한 사용법은 Pandas pd.get_dummies() 사용법 정리에서도 확인할 수 있어요. [1] (https://jimmy-ai.tistory.com/263)
