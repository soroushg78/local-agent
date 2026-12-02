```python
import numpy as np
import seaborn as sns
sns.set_theme()
mpg = sns.load_dataset("mpg")
```

```python
sns.regplot(data=mpg, x="weight", y="acceleration")
```

```python
sns.regplot(data=mpg, x="weight", y="mpg", order=2)
```

```python
sns.regplot(data=mpg, x="displacement", y="mpg", logx=True)
```

```python
sns.regplot(data=mpg, x="horsepower", y="mpg", lowess=True)
```

```python
sns.regplot(x=mpg["weight"], y=mpg["origin"].eq("usa").rename("from_usa"), logistic=True)
```

```python
sns.regplot(data=mpg, x="horsepower", y="weight", robust=True)
```

```python
sns.regplot(data=mpg, x="weight", y="horsepower", ci=None)
```

```python
sns.regplot(data=mpg, x="cylinders", y="weight", x_jitter=.15)
```

```python
sns.regplot(data=mpg, x="cylinders", y="acceleration", x_estimator=np.mean, order=2)
```

```python
sns.regplot(data=mpg, x="weight", y="mpg", x_bins=np.arange(2000, 5500, 250), order=2)
```

```python
sns.regplot(
    data=mpg, x="weight", y="horsepower",
    ci=99, marker="x", color=".3", line_kws=dict(color="r"),
)
```
