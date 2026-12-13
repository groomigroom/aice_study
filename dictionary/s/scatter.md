# 예시1
```python
plt.scatter(x,y,color='r',s=20)#선 그래프 그리기
plt.plot(x,coef_intercept,color='blue')#coef 값 그래프 내에 텍스트 삽입하기
plt.text(7,20,'coef = %.0f'%reg.coef_[0], size = 12)
```
```
제시된 코드는 파이썬의 시각화 라이브러리인 matplotlib.pyplot (plt)을 사용하여 산점도(실제 데이터 점)와 회귀선(직선)을 함께 그리고,
그래프 내부에 기울기(coef) 값을 텍스트로 표시하는 코드입니다.
작성하신 코드가 주석과 한 줄로 붙어 있는데, 원래는 줄바꿈이 되어 있는 3개의 실행문입니다.
각 줄의 의미는 다음과 같습니다.
```
# 산점도 그리기 (실제 데이터 표시)

```python
plt.scatter(x, y, color='r', s=20)
```
* plt.scatter(x, y): x축과 y축 데이터를 이용해 점(산점도)을 찍습니다. 보통 머신러닝에서 실제 정답 데이터를 나타낼 때 사용합니다.
* color='r': 점의 색상을 빨간색(Red)으로 지정합니다.
* s=20: 점의 크기(Size)를 20으로 설정합니다.

# 선 그래프 그리기 (회귀선 표시)

```python
plt.plot(x, coef_intercept, color='blue')
```
* plt.plot(x, coef_intercept): x값에 따른 예측값(coef_intercept)을 연결해 선을 그립니다. 선형 회귀 분석에서 모델이 학습한 예측 직선(추세선)을 그릴 때 사용합니다.
* color='blue': 선의 색상을 파란색(Blue)으로 지정합니다.

# 그래프 내에 텍스트 삽입하기 (기울기 값 표시)

```python
plt.text(7, 20, 'coef = %.0f'%reg.coef_[0], size=12)
```
* plt.text(7, 20, ...): 그래프 내부의 x좌표 7, y좌표 20 위치에 글자를 넣습니다.
* 'coef = %.0f'%reg.coef_[0]:
```
reg.coef_[0]은 선형 회귀 모델(reg)이 계산한 첫 번째 기울기(가중치) 값을 의미합니다.
'%.0f'는 해당 숫자를 소수점 첫째 자리에서 반올림하여 정수 형태(소수점 0자리)로 출력하라는 포맷팅 기호입니다. (예: 기울기가 2.8이면 coef = 3으로 표시됨)
```
* size=12: 글자 크기를 12로 설정합니다.

# 참고 (코드 실행 시 주의점)
질문하신 것처럼 주석(#) 뒤에 줄바꿈 없이 바로 다음 코드가 이어지면, 주석 뒷부분의 코드까지 모두 주석으로 처리되어 실행되지 않습니다. 실제로 실행할 때는 반드시 아래처럼 줄을 나누어 작성해야 합니다.
```python
plt.scatter(x, y, color='r', s=20)
# 선 그래프 그리기
plt.plot(x, coef_intercept, color='blue')
# coef 값 그래프 내에 텍스트 삽입하기
plt.text(7, 20, 'coef = %.0f' % reg.coef_[0], size=12)
plt.show() # 그래프 화면 출력
```
