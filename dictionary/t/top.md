```
pandas의 describe()에서 top은 해당 열에서 가장 많이 등장하는 값(최빈값)을 뜻합니다. 
주로 문자열(object)이나 범주형(category) 열을 요약할 때 나타나며, 바로 아래 행인 
freq는 그 top 값이 몇 번 나왔는지(빈도수)를 보여줍니다. 
[1] (https://dduniverse.tistory.com/entry/pandas-describe%EB%A5%BC-%EC%82%AC%EC%9A%A9%ED%95%98%EC%97%AC-object-%EB%8D%B0%EC%9D%B4%ED%84%B0%EA%B9%8C%EC%A7%80-%ED%99%95%EC%9D%B8%ED%95%98%EA%B8%B0), [2] (https://re-b-iew.tistory.com/65), [3] (https://woogong80.tistory.com/290), [4] (https://blog.naver.com/inikim98/223007283360)
```
# 함께 나오는 요약 항목
```
• count: 결측치(NaN)를 제외한 데이터 개수
• unique: 중복을 제외한 고유값의 개수
• top: 가장 자주 등장하는 값(최빈값)
• freq: top 값의 등장 횟수 
[1] (https://everyday-joyful.tistory.com/entry/describe-%EB%B2%94%EC%A3%BC%ED%98%95-%EB%B3%80%EC%88%98%EC%97%90-%EC%A0%81%EC%9A%A9%ED%95%98%EC%97%AC-%EA%B8%B0%EC%88%A0-%ED%86%B5%EA%B3%84%EB%9F%89-%ED%99%95%EC%9D%B8), [2] (https://dduniverse.tistory.com/entry/pandas-describe%EB%A5%BC-%EC%82%AC%EC%9A%A9%ED%95%98%EC%97%AC-object-%EB%8D%B0%EC%9D%B4%ED%84%B0%EA%B9%8C%EC%A7%80-%ED%99%95%EC%9D%B8%ED%95%98%EA%B8%B0), [3] (https://re-b-iew.tistory.com/65), [4] (https://woogong80.tistory.com/290), [5] (https://blog.naver.com/inikim98/223007283360)
```
# 언제 보이고 어떻게 쓰나요?
```
기본 df.describe()는 숫자형 열만 보여주므로, 
top을 보려면 include 옵션을 줘야 합니다. 
[1] (https://dduniverse.tistory.com/entry/pandas-describe%EB%A5%BC-%EC%82%AC%EC%9A%A9%ED%95%98%EC%97%AC-object-%EB%8D%B0%EC%9D%B4%ED%84%B0%EA%B9%8C%EC%A7%80-%ED%99%95%EC%9D%B8%ED%95%98%EA%B8%B0), [2] (https://blog.naver.com/inikim98/223007283360)
```
```python
df.describe(include="object")  # 문자열/범주형 열 요약
df.describe(include="all")     # 숫자형 + 범주형 함께 요약(숫자형 칸은 NaN)
```
```
자세한 옵션이나 예제는 pandas describe() 사용법 정리나 object 데이터 포함 describe() 가이드, describe() 메서드 세부사항 예제에서 확인할 수 있습니다. [1] (https://kongdols-room.tistory.com/172), [2] (https://dduniverse.tistory.com/entry/pandas-describe%EB%A5%BC-%EC%82%AC%EC%9A%A9%ED%95%98%EC%97%AC-object-%EB%8D%B0%EC%9D%B4%ED%84%B0%EA%B9%8C%EC%A7%80-%ED%99%95%EC%9D%B8%ED%95%98%EA%B8%B0), [3] (https://woogong80.tistory.com/290)
원하는 열의 데이터 타입이나 동점 최빈값 처리가 궁금하다면 알려 주세요. 실제 출력 결과에 맞춰 해석 포인트를 짚어 드릴게요.
```
