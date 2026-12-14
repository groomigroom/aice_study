astype()는 파이썬의 Pandas(판다스)나 NumPy(넘파이)에서 데이터의 자료형(dtype)을 원하는 타입으로 한 번에 변환하는 메서드입니다. [1] (https://m.blog.naver.com/luvwithcat/222213266047)
파이썬 기본 내장 함수가 아니라 주로 데이터 분석 라이브러리에서 사용하며, 문자열(object)을 숫자(int, float)로 바꾸거나 숫자를 범주형(category)으로 바꿀 때 자주 씁니다. [1] (https://yganalyst.github.io/data_handling/Pd_7/), [2] (https://m.blog.naver.com/life4happy/222474052209)

주요 사용법

1. Pandas DataFrame / Series에서 사용
• 특정 열(Column) 변환. df['열이름'] = df['열이름'].astype('int')처럼 원하는 타입을 지정합니다.
• 여러 열 동시 변환. 딕셔너리 형태로 열마다 다른 타입을 한 번에 지정할 수 있습니다.python
df = df.astype({'col1': 'int', 'col2': 'float', 'col3': 'str'})
코드를 사용할 때는 주의가 필요합니다.
• 원본 유지 주의. astype()은 변환된 새로운 객체(사본)를 반환하므로, 원본에 반영하려면 변수에 다시 할당해야 합니다. [1] (https://wikidocs.net/151412), [2] (https://www.youtube.com/watch?v=Z6S2ORzvxCw), [3] (https://junorionblog.co.kr/pandas-%EC%9E%90%EB%A3%8C%ED%98%95%EB%B3%80%ED%99%98astype/), [4] (https://m.blog.naver.com/luvwithcat/222213266047), [5] (https://yganalyst.github.io/data_handling/Pd_7/)
2. NumPy 배열(ndarray)에서 사용
• 배열 전체 요소의 데이터 타입을 일괄 변경합니다. [1] (https://m.blog.naver.com/luvwithcat/222213266047), [2] (https://engineer-mole.tistory.com/85)
python
import numpy as np
arr = np.array([1.2, 2.5, 3.7])
arr_int = arr.astype(int)  # 결과: array([1, 2, 3]) (소수점 이하 버림)
코드를 사용할 때는 주의가 필요합니다.

사용 시 주의사항

• 변환 불가 데이터 에러. 숫자 형태로 바꿀 수 없는 문자(예: 'abc')나 결측치(NaN)가 섞여 있으면 기본적으로 ValueError가 발생합니다.
• 예외 처리 옵션. 에러를 피하고 변환할 수 없는 값만 원래대로 두고 싶다면 errors='ignore' 옵션을 추가합니다. [1] (https://kimpanda.tistory.com/63), [2] (https://wikidocs.net/151412), [3] (https://carlieko.tistory.com/13)
혹시 astype()을 쓰다가 특정 에러(예: ValueError, TypeError)가 발생했거나, 원하는 데이터 변환 코드가 있다면 상황을 알려주세요. 해결 방법을 바로 안내해 드릴 수 있습니다.
