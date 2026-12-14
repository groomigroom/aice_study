```
rcParams는 파이썬 시각화 라이브러리인 Matplotlib의 '런타임 구성 매개변수(Runtime Configuration Parameters)'를 저장하는 딕셔너리 형태의 객체입니다.
그래프를 그릴 때마다 매번 폰트, 크기, 선 굵기 등을 일일이 지정하지 않고, Matplotlib 공식 문서에서 안내하는 것처럼 프로그램 실행 중에 전체 그래프의 기본 스타일을 한 번에 설정할 때 사용합니다. 
```

# 주요 특징 및 사용 예시

* 전역 기본값 제어. 한 번 값을 변경해 두면 이후에 생성되는 모든 차트에 해당 스타일이 자동으로 적용됩니다.
* 딕셔너리 방식 사용. 키(Key)와 값(Value)을 지정하듯 대괄호([])를 사용해 원하는 속성을 손쉽게 수정할 수 있습니다.

```python
import matplotlib.pyplot as plt

# 한글 폰트 깨짐 방지 설정 (윈도우 기준)
plt.rcParams['font.family'] = 'Malgun Gothic'

# 마이너스(-) 기호 깨짐 방지
plt.rcParams['axes.unicode_minus'] = False

# 기본 그래프 크기 설정 (가로 10, 세로 6 인치)
plt.rcParams['figure.figsize'] = (10, 6)

# 기본 글자 크기 및 선 굵기 설정
plt.rcParams['font.size'] = 12
plt.rcParams['lines.linewidth'] = 2
```

# 자주 쓰이는 주요 설정 항목

* font.family / font.size. 그래프 내 텍스트의 글꼴과 크기를 지정합니다.
* axes.unicode_minus. 폰트 변경 후 음수 부호(-)가 네모(□)로 깨지는 현상을 막기 위해 False로 설정합니다.
* figure.figsize / figure.dpi. 캔버스의 기본 가로·세로 비율과 해상도를 조절합니다.
