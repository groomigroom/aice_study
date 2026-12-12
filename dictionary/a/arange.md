np.arange는 NumPy(np)에서 지정한 범위 안에서 일정한 간격(step)으로 숫자를 만들어 NumPy 배열(ndarray)로 돌려주는 함수예요. 파이썬 기본 range()와 비슷하지만, 실수 간격을 쓸 수 있고 배열로 바로 연산할 수 있다는 점이 달라요. [1] (https://wikidocs.net/263249), [2] (https://codepractice.tistory.com/88), [3] (https://ex-em.com/ko/academy/Chapter2-AIalgorithm), [4] (https://jimmy-ai.tistory.com/45)

기본 사용법

python
np.arange(start, stop, step, dtype=None)
코드를 사용할 때는 주의가 필요합니다.
• start (선택, 기본값 0): 시작 숫자 (포함)
• stop (필수): 끝 숫자 (미포함, [start, stop) 반열린구간)
• step (선택, 기본값 1): 숫자 사이 간격
• dtype (선택): 배열 자료형 지정(미지정 시 인자에서 자동 추론) [1] (https://www.youtube.com/watch?v=e-ZWcJ2JGnE&t=26), [2] (https://codepractice.tistory.com/88), [3] (https://jimmy-ai.tistory.com/45)

사용 예시

• np.arange(5) → array([0, 1, 2, 3, 4])
• np.arange(2, 8, 2) → array([2, 4, 6])
• np.arange(1.0, 2.0, 0.25) → array([1. , 1.25, 1.5 , 1.75]) [1] (https://translate.google.com/translate?u=https://www.quora.com/How-do-I-use-NumPy-arange&hl=ko&sl=en&tl=ko&client=sge), [2] (https://ex-em.com/ko/academy/Chapter2-AIalgorithm)

range()와 핵심 차이

• 자료형과 연산: np.arange()는 ndarray를 바로 만들어서 arr * 2 같은 벡터 연산이 편해요. range()는 반복 규칙만 가진 객체라 배열 연산에 바로 쓰기 어렵고 메모리 효율이 좋아요.
• 소수점(float) 간격: np.arange()는 0.1, 0.5 같은 실수 간격을 지원하지만, range()는 정수만 지원해요. (실수 끝점 근처에서는 부동소수점 오차 때문에 np.linspace()가 더 깔끔할 때도 있어요.) [1] (https://wikidocs.net/263932), [2] (https://ex-em.com/ko/academy/Chapter2-AIalgorithm), [3] (https://thebook.io/007029/0253/), [4] (https://jimmy-ai.tistory.com/45), [5] (https://for-data-science.tistory.com/5)
자세한 비교는 Jimmy AI의 np.arange 사용법 정리에서도 확인할 수 있어요. [1] (https://jimmy-ai.tistory.com/45)
원하시는 방향에 맞춰 더 도와드릴게요:
• 실수 간격·부동소수점 주의점 및 np.linspace와의 차이
• 실전 활용 예제 (인덱싱, 그래프 x축 생성 등)
• 다른 배열 생성 함수 (np.zeros, np.ones 등) 비교
어떤 부분이 궁금하신가요?
