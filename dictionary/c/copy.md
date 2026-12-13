파이썬에서 .copy()는 기존 객체를 바탕으로 새로운 복사본 객체를 만드는 메서드예요. b = a처럼 단순 대입을 하면 같은 객체를 가리키는 이름(참조)만 하나 더 생기지만, .copy()를 쓰면 별도의 새 객체가 만들어집니다. [1] (https://m.blog.naver.com/artmancg/223476639641), [2] (https://seungriyou.github.io/posts/python-shallow-copy-and-deep-copy/), [3] (https://www.youtube.com/watch?v=Ezbitv-1paU)

1. 기본 자료형(리스트, 딕셔너리, 셋)에서의 .copy()

• 얕은 복사(Shallow Copy)를 수행해요.
• 바깥쪽(최상위) 객체는 새로 만들어져서 한쪽에 요소를 추가하거나 삭제해도 다른 쪽에 영향을 주지 않아요.
• 다만 리스트 안에 리스트나 딕셔너리처럼 중첩된 가변 객체(mutable)가 있다면, 그 안쪽 객체의 참조(주소)는 함께 공유해요. 그래서 안쪽 객체의 값을 바꾸면 양쪽 모두 바뀝니다. [1] (https://jjuke-brain.tistory.com/entry/%ED%8C%8C%EC%9D%B4%EC%8D%AC-%EB%A6%AC%EC%8A%A4%ED%8A%B8%EC%9D%98-%ED%95%A0%EB%8B%B9%EA%B3%BC-%EB%B3%B5%EC%82%AC-copy%EC%99%80-deepcopy), [2] (https://www.inflearn.com/community/questions/1777612/%EC%96%95%EC%9D%80-%EB%B3%B5%EC%82%AC-shallow-copy-%EC%99%80-%EA%B9%8A%EC%9D%80-%EB%B3%B5%EC%82%AC-deep-copy-%EC%9D%98-%EC%B0%A8%EC%9D%B4), [3] (https://m.blog.naver.com/artmancg/223476639641)
python
a = [1, 2, [3, 4]]
b = a.copy()

b.append(5)       # b만 바뀜: a는 [1, 2, [3, 4]], b는 [1, 2, [3, 4], 5]
b[2].append(99)  # 내부 리스트 공유: a와 b 둘 다 [3, 4, 99]로 바뀜
코드를 사용할 때는 주의가 필요합니다.

2. 주의할 점과 대안

• 완전히 독립적인 복사(깊은 복사, Deep Copy)가 필요하면 copy 모듈의 deepcopy()를 사용해요 (from copy import deepcopy; c = deepcopy(a)).
• pandas DataFrame / Series의 .copy()는 기본값이 deep=True라서, 파이썬 기본 리스트와 달리 기본적으로 깊은 복사를 수행해 원본과 독립된 사본을 만듭니다. [1] (https://www.inflearn.com/community/questions/1777612/%EC%96%95%EC%9D%80-%EB%B3%B5%EC%82%AC-shallow-copy-%EC%99%80-%EA%B9%8A%EC%9D%80-%EB%B3%B5%EC%82%AC-deep-copy-%EC%9D%98-%EC%B0%A8%EC%9D%B4), [2] (https://wikidocs.net/214904), [3] (https://www.youtube.com/watch?v=Bjsv-ip4Ruk&t=57)
원본을 완전히 분리하고 싶은지 중첩 구조 여부와 함께 리스트·딕셔너리 같은 기본 자료형인지 pandas DataFrame인지 알려주시면, 상황에 맞는 정확한 복사 코드와 예시를 보여드릴게요.
