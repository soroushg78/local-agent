```python
import seaborn as sns
sns.set_theme()
mpg = sns.load_dataset("mpg")
```

```python
sns.residplot(data=mpg, x="weight", y="displacement")
```

```python
sns.residplot(data=mpg, x="horsepower", y="mpg")
```

```python
sns.residplot(data=mpg, x="horsepower", y="mpg", order=2)
```

```python
sns.residplot(data=mpg, x="horsepower", y="mpg", lowess=True, line_kws=dict(color="r"))
```
