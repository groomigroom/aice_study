```python
X = df_preset.drop("Time_Driving", axis=1)
y = df_preset["Time_Driving"]
```
```python
from sklearn.model_selection import train_test_split
```
```python
X_train, X_valid, y_train, y_valid = train_test_split(X, y, test_size=0.2, random_state=42)
```
