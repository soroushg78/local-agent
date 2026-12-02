```python
import seaborn.objects as so
from seaborn import load_dataset
tips = load_dataset("tips")
```

```python
so.Plot(tips, x="day").add(so.Bar(), so.Count())
```

```python
so.Plot(tips, x="day", color="sex").add(so.Bar(), so.Count(), so.Dodge())
```

```python
so.Plot(tips, x="size").add(so.Bar(), so.Count())
```

```python
so.Plot(tips, y="size").add(so.Bar(), so.Count())
```
