np.nan은 Not a Number(숫자가 아님)를 뜻하며, NumPy나 Pandas에서 결측치(비어 있거나 정의할 수 없는 값)를 나타낼 때 쓰는 특수한 부동소수점(float) 값이에요. [1] (https://translate.google.com/translate?u=https://www.quora.com/What-is-nan-in-NumPy&hl=ko&sl=en&tl=ko&client=sge), [2] (https://wikidocs.net/274492), [3] (https://peter-codinglife.tistory.com/104)

핵심 특징

• 자료형이 float임: 정수 배열에 np.nan이 들어가면 배열 전체가 부동소수점(float64) 타입으로 바뀝니다.
• 연산에 섞이면 결과가 nan: 1 + np.nan처럼 일반 산술 연산이나 np.sum(), np.mean()에 포함되면 결과도 nan이 됩니다.
• 자기 자신과도 같지 않음: np.nan == np.nan은 False가 나오므로, 여부를 확인할 때는 == 대신 np.isnan()을 써야 합니다. [1] (https://www.youtube.com/watch?v=u8xuo_4QfA8), [2] (https://balang.tistory.com/144), [3] (https://wikidocs.net/274492)

자주 쓰는 활용법

• 결측치 여부 확인: np.isnan(x)로 True/False를 확인합니다.
• 결측치 제외 계산: np.nansum(), np.nanmean(), np.nanmin(), np.nanmax()처럼 nan을 무시하고 계산하는 함수를 활용할 수 있습니다. [1] (https://www.youtube.com/watch?v=u8xuo_4QfA8), [2] (https://wikidocs.net/274492), [3] (https://balang.tistory.com/144)
원하시는 방향에 맞춰 더 자세히 알려드릴 수 있어요:
• 사용 예시 코드 (배열 생성, np.isnan, nan* 함수 활용)
• 파이썬 None과의 차이점
• Pandas에서 결측치 채우기/제거하기
