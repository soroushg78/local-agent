```python
import seaborn.objects as so
from seaborn import load_dataset
penguins = load_dataset("penguins")
```

```python
so.Plot(penguins, "island").add(so.Bar(), so.Hist())
```

```python
p = so.Plot(penguins, "flipper_length_mm")
p.add(so.Bars(), so.Hist())
```

```python
p.add(so.Bars(), so.Hist(bins=20))
```

```python
p.add(so.Bars(), so.Hist(binwidth=5))
```

```python
p.add(so.Bars(), so.Hist(stat="proportion"))
```

```python
p = p.facet("island")
p.add(so.Bars(), so.Hist(stat="proportion"))
```

```python
p.add(so.Bars(), so.Hist(stat="proportion", common_norm=False))
```

```python
p.add(so.Bars(), so.Hist(stat="proportion", common_norm=["col"]), color="sex")
```

```python
p.add(so.Area(), so.Hist(), color="sex")
```

```python
p.add(so.Bars(), so.Hist(), so.Stack(), color="sex")
```
