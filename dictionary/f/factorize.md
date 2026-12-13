# pd.factorize(df['airline'])[0].reshape(-1, 1)
df['airline'] 같은 문자/범주형 열을 0, 1, 2… 같은 정수 코드로 바꾼 뒤, (행 개수, 1) 모양의 2차원 배열로 만드는 코드예요. [1] (https://velog.io/@jihyunko/%EB%B2%94%EC%A3%BC%ED%98%95-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%A0%84%EC%B2%98%EB%A6%AC), [2] (https://velog.io/@stand_hyo/Python-numpy%EC%97%90%EC%84%9C-reshape-11%EA%B0%80-%EB%AC%B4%EC%97%87%EC%9D%BC%EA%B9%8C), [3] (https://sikaleo.tistory.com/67)

조각별로 뜯어보기

• pd.factorize(df['airline']): 범주형 값을 정수 인코딩으로 바꿔주고 (정수_배열, 고유_라벨_목록) 튜플을 돌려줘요.
• [0]: 그중 정수 코드 배열(1차원)만 꺼내는 부분이에요.
• .reshape(-1, 1): 1차원 배열을 열이 1개인 2차원 배열로 바꿉니다. -1은 원래 길이에 맞춰 행 수를 자동으로 계산하라는 뜻이에요. [1] (https://rfriend.tistory.com/345), [2] (https://velog.io/@jihyunko/%EB%B2%94%EC%A3%BC%ED%98%95-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%A0%84%EC%B2%98%EB%A6%AC), [3] (https://velog.io/@stand_hyo/Python-numpy%EC%97%90%EC%84%9C-reshape-11%EA%B0%80-%EB%AC%B4%EC%97%87%EC%9D%BC%EA%B9%8C), [4] (https://sikaleo.tistory.com/67)

예시로 보면

df['airline']이 ['대한항공', '아시아나', '대한항공']이라면:
1. pd.factorize(...)[0] → array([0, 1, 0]) (shape: (3,))
2. .reshape(-1, 1) → array([[0], [1], [0]]) (shape: (3, 1))

언제 쓰나?

• 2차원 입력을 요구하는 전처리기나 모델(예: 일부 scikit-learn 변환기·입력 파이프라인)에 한 열짜리 피처로 넘길 때 자주 써요. [1] (https://sikaleo.tistory.com/67)
• 주의할 점: df['새컬럼'] = ...처럼 데이터프레임의 단일 열에 바로 넣을 때는 보통 1차원 배열이 필요해서 reshape(-1, 1)을 붙이면 모양이 안 맞아 오류가 날 수 있어요. 열 대입이라면 [0]까지만 쓰거나 df[['새컬럼']] 형태로 맞춰야 합니다.
자세한 내용은 numpy reshape(-1, 1) 정리나 factorize 활용 예시에서 흐름을 같이 볼 수 있어요. [1] (https://velog.io/@jihyunko/%EB%B2%94%EC%A3%BC%ED%98%95-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%A0%84%EC%B2%98%EB%A6%AC), [2] (https://velog.io/@stand_hyo/Python-numpy%EC%97%90%EC%84%9C-reshape-11%EA%B0%80-%EB%AC%B4%EC%97%87%EC%9D%BC%EA%B9%8C)
