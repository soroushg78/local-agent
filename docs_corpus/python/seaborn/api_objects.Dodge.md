```python
import seaborn.objects as so
from seaborn import load_dataset
tips = load_dataset("tips").astype({"time": str})
```

```python
(
    so.Plot(tips, "day", color="time")
    .add(so.Bar(), so.Count(), so.Dodge())
)
```

```python
p = so.Plot(tips, "day", color="time")
p.add(so.Bar(), so.Count(), so.Dodge())
```

```python
p.add(so.Bar(), so.Count(), so.Dodge(empty="fill"))
```

```python
p.add(so.Bar(), so.Count(), so.Dodge(empty="drop"))
```

```python
p = so.Plot(tips, "day", "total_bill", color="sex")
p.add(so.Bar(), so.Agg("sum"), so.Dodge(gap=.1))
```

```python
p.add(so.Dot(), so.Dodge(), fill="smoker")
```

```python
p.add(so.Dot(), so.Dodge(by=["color"]), fill="smoker")
```

```python
p.add(so.Dot(), so.Dodge(), so.Jitter())
```
