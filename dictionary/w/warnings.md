```python
import warnings 

#경고 메시지를 무시하도록 설정하기
warnings.filterwarnings('ignore')
```

실행 중에 뜨는 경고(Warning) 메시지를 화면에 출력하지 않고 숨기도록 설정하는 코드예요.
* import warnings: 파이썬 내장 경고 제어 모듈을 불러옵니다.
• #경고 메시지를 무시하도록 설정하기: 주석으로, 실행에는 영향이 없어요.
• warnings.filterwarnings('ignore'): 경고를 걸러내는 규칙에 'ignore'를 추가해 경고 문구를 숨깁니다. [1] (https://docs.python.org/ko/3/library/warnings.html), [2] (https://tmdhhey.tistory.com/10), [3] (https://ryuding.tistory.com/163)

꼭 알아둘 점

• 에러는 막지 못함: KeyError, IndexError 같은 실제 오류(Error)는 그대로 뜨고 실행이 멈춰요. [1] (https://m.blog.naver.com/kiaelf/222537095171), [2] (https://ryuding.tistory.com/163)
• 언제 쓰나: pandas나 딥러닝 라이브러리(예: Keras/TensorFlow)를 쓰다 보면 버전 변경이나 구버전 문법 안내 때문에 출력이 지저분해질 때 노트북/스크립트 출력을 깔끔하게 만들려고 자주 넣어요. [1] (https://m.blog.naver.com/kiaelf/222537095171), [2] (https://yjs-program.tistory.com/304), [3] (https://frhyme.github.io/python-lib/python_ignore_warining/), [4] (https://ryuding.tistory.com/163)
• 주의: 나중에 라이브러리 업데이트 때 코드가 깨질 신호까지 놓칠 수 있으니, 디버깅할 때는 빼거나 warnings.filterwarnings('default')로 되돌려 보는 편이 좋아요. [1] (https://wikidocs.net/254635), [2] (https://tmdhhey.tistory.com/10), [3] (https://yjs-program.tistory.com/304)
