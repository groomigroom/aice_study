```python
from sklearn.preprocessing import RobustScaler
```
```python
rs = RobustScaler()
X_train = rs.fit_transform(X_train)
X_valid = rs.transform(X_valid)
print(round(np.max(X_valid)))
```
