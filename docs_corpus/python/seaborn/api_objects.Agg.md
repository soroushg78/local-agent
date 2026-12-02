```python
import seaborn.objects as so
from seaborn import load_dataset
diamonds = load_dataset("diamonds")
```

```python
p = so.Plot(diamonds, "clarity", "carat")
p.add(so.Bar(), so.Agg())
```

```python
p.add(so.Bar(), so.Agg("median"))
```

```python
p.add(so.Bar(), so.Agg(lambda x: x.quantile(.75) - x.quantile(.25)))
```

```python
p.add(so.Bar(), so.Agg(), so.Dodge(), color="cut")
```

```python
so.Plot(diamonds, "carat", "clarity").add(so.Bar(), so.Agg())
```
