loc는 파이썬의 pandas 라이브러리에서 데이터프레임(DataFrame)의 행이나 열을 '라벨(이름)' 또는 '불리언(참/거짓) 조건'으로 선택·조회·수정할 때 쓰는 인덱서(indexer)로, location(위치/라벨 위치)의 약자예요. [1] (https://bigdaheta.tistory.com/41), [2] (https://wikidocs.net/229370), [3] (https://coduking.tistory.com/entry/Python-Pandas-DataFrame-%ED%95%A8%EC%88%98-loc-iloc), [4] (https://www.youtube.com/watch?v=dl4PHaPXFW4)

기본 문법

df.loc[행_라벨, 열_라벨] 형태로 쓰며, 뒤의 열 라벨은 생략할 수 있어요. [1] (https://mrlazydev.tistory.com/entry/%ED%8C%8C%EC%9D%B4%EC%8D%AC-pandas-loc-%EA%B0%9C%EB%85%90%EA%B3%BC-%EC%98%88%EC%A0%9C-%EC%82%AC%EC%9A%A9%EB%B2%95-%EB%8D%B0%EC%9D%B4%ED%84%B0-%EC%9D%B8%EB%8D%B1%EC%8B%B1%EA%B3%BC-%EC%8A%AC%EB%9D%BC%EC%9D%B4%EC%8B%B1-%EB%B0%A9%EB%B2%95), [2] (https://docs.kanaries.net/ko/topics/Pandas/dataframe-loc)
• 단일 행·열 선택: df.loc['kim', 'score']처럼 인덱스 이름과 열 이름으로 특정 값을 가져와요.
• 슬라이싱(끝 라벨 포함): df.loc['a':'c']처럼 쓰면 'a'부터 'c'까지 끝 라벨을 포함해서 잘라와요.
• 조건 필터링: df.loc[df['score'] >= 80, ['name', 'score']]처럼 조건에 맞는 행을 고르면서 원하는 열만 함께 뽑을 수 있어요.
• 값 수정: df.loc['kim', 'score'] = 95처럼 지정한 위치의 값을 바로 바꿀 수도 있어요. [1] (https://wikidocs.net/193903), [2] (https://coduking.tistory.com/entry/Python-Pandas-DataFrame-%ED%95%A8%EC%88%98-loc-iloc), [3] (https://www.youtube.com/watch?v=dl4PHaPXFW4)

iloc와의 핵심 차이

• loc: 인덱스·열의 이름(라벨) 기준이며, 슬라이싱할 때 끝 값도 포함해요. (인덱스가 숫자로 되어 있어도 '순서'가 아니라 '그 이름의 인덱스'를 찾아요.)
• iloc: 0부터 시작하는 정수 순서(위치) 기준이며, 슬라이싱할 때 끝 값은 포함하지 않아요. [1] (https://kongdols-room.tistory.com/113), [2] (https://wikidocs.net/193903), [3] (https://wikidocs.net/229370), [4] (https://coduking.tistory.com/entry/Python-Pandas-DataFrame-%ED%95%A8%EC%88%98-loc-iloc)
자세한 예시는 위키독스 데이터프레임 인덱싱 정리에서도 함께 볼 수 있어요. [1] (https://wikidocs.net/193903)
원하시는 데이터 구조(인덱스·열 이름 형태)나 겪고 계신 상황(특정 행 추출, 조건 필터링, 값 수정, 에러 해결 등)을 알려주시면 딱 맞는 예시 코드를 바로 짜드릴게요.
