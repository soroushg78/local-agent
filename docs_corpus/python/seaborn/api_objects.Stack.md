```python
import seaborn.objects as so
from seaborn import load_dataset
titanic = load_dataset("titanic").sort_values("alive", ascending=False)
```

```python
so.Plot(titanic, x="class", color="sex").add(so.Bar(), so.Count(), so.Stack())
```

```python
(
    so.Plot(titanic, x="age", alpha="alive")
    .facet("sex")
    .add(so.Bars(), so.Hist(binwidth=10), so.Stack())
)
```
