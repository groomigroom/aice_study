NumPy의 reshape는 배열의 원소(데이터)는 그대로 유지한 채, 차원과 모양(shape)만 새롭게 바꾸는 기능이에요. arr.reshape(...) 메서드나 np.reshape(arr, ...) 함수 형태로 사용합니다. [1] (https://yganalyst.github.io/data_handling/memo_5/), [2] (https://supermemi.tistory.com/entry/Python-3-Numpy-reshape-%ED%95%A8%EC%88%98%EB%9E%80), [3] (https://docs.kanaries.net/ko/topics/NumPy/numpy-reshape), [4] (https://fictitious.tistory.com/47)

핵심 특징

• 원소 개수 일치 필수: 변경 전후 전체 원소 개수가 같아야 해요. 예를 들어 원소가 12개인 배열은 (3, 4)나 (2, 6), (2, 2, 3)으로 바꿀 수 있지만, 9개짜리 (3, 3) 모양으로는 바꿀 수 없고 ValueError가 납니다. [1] (https://wikidocs.net/251857), [2] (https://for-data-science.tistory.com/6), [3] (https://docs.kanaries.net/ko/topics/NumPy/numpy-reshape)
• -1의 의미: 한 차원에 -1을 넣으면 전체 원소 수와 다른 차원을 기준으로 남은 크기를 자동으로 계산해 줘요. 한 번에 -1은 하나만 쓸 수 있고, reshape(-1)처럼 쓰면 1차원 배열로 쫙 펴줍니다. [1] (https://rfriend.tistory.com/345), [2] (https://domybestinlife.tistory.com/149)
• 순서 바꿈(transpose)과는 다름: reshape는 행·열의 축 순서를 뒤집는 게 아니라, 기존 데이터 순서를 기준으로 모양만 다시 묶어줍니다. [1] (https://docs.kanaries.net/ko/topics/NumPy/numpy-reshape), [2] (https://wikidocs.net/251857)

사용 예시

python
import numpy as np

a = np.arange(1, 13)  # 원소 12개짜리 1차원 배열: shape (12,)

b = a.reshape(3, 4)    # 3행 4열 2차원 배열: shape (3, 4)
c = a.reshape(2, -1)   # 행을 2로 고정하고 열은 자동 계산(6): shape (2, 6)
d = b.reshape(-1)      # 다시 1차원 배열로 변환: shape (12,)
코드를 사용할 때는 주의가 필요합니다.
더 자세한 활용법은 위키독스 np.reshape 설명이나 NumPy reshape -1 설명에서도 확인해 볼 수 있어요. [1] (https://wikidocs.net/251857), [2] (https://rfriend.tistory.com/345)
원하시는 방향을 알려주시면 예제나 설명을 더 맞춰드릴게요:
• 2차원·3차원 변환 및 이미지·모델 입력용 활용 예시
• ravel·flatten·transpose와의 차이점
• 지금 작성 중인 코드나 오류 메시지 공유
