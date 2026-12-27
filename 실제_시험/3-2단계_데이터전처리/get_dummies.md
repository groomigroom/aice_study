```python
df_na = df2.dropna()
df_na
```

```python
df_preset = pd.get_dummies(data=df_na, columns=['Address1', 'Address2'])
df_preset.info()
```
