사이킷런(scikit-learn) 라이브러리에서 분류용 의사결정나무(Decision Tree) 모델을 가져오는 코드입니다. [1] (https://jfun.tistory.com/41), [2] (https://blog.naver.com/ej_stage/223928669788?fromRss=true&trackingCode=rss)

코드 의미 쪼개기

• from sklearn.tree: 머신러닝 라이브러리인 scikit-learn(sklearn) 안에서 트리 기반 알고리즘들이 모여 있는 tree 모듈을 지정합니다.
• import DecisionTreeClassifier: 그 모듈 안에 있는 분류(Classification)용 의사결정나무 모델 클래스를 현재 코드에서 쓸 수 있도록 불러옵니다. [1] (https://jfun.tistory.com/41), [2] (https://blog.naver.com/ej_stage/223928669788?fromRss=true&trackingCode=rss)

의사결정나무란?

• 스무고개처럼 조건(질문)을 차례대로 세워 예/아니오로 데이터를 나누며 정답(클래스)을 예측하는 알고리즘입니다.
• 숫자를 연속적으로 예측하는 회귀용은 DecisionTreeRegressor를 쓰고, 범주(클래스)를 나누는 분류용은 DecisionTreeClassifier를 사용합니다. [1] (https://blog.naver.com/breezehome50/222365344211?viewType=pc), [2] (https://wikidocs.net/324605), [3] (https://jfun.tistory.com/41), [4] (https://blog.naver.com/ej_stage/223928669788?fromRss=true&trackingCode=rss)
원하시는 방향에 맞춰 더 자세히 알려드릴 수 있어요:
모델 생성·학습·예측 기본 코드 예시트리 시각화 방법(export_graphviz / plot_tree)과적합을 줄이는 주요 옵션(max_depth 등)
어떤 부분이 궁금하신가요?
