```python
import seaborn.objects as so
from seaborn import load_dataset
penguins = load_dataset("penguins")
```

```python
p = so.Plot(penguins, x="flipper_length_mm")
p.add(so.Area(), so.KDE())
```

```python
p.add(so.Area(), so.KDE(bw_adjust=0.25))
```

```python
p2 = p.add(so.Bars(alpha=.3), so.Hist("density"))
p2.add(so.Line(), so.KDE())
```

```python
p2.add(so.Line(), so.KDE(cut=0))
```

```python
so.Plot(penguins, y="flipper_length_mm").add(so.Area(), so.KDE())
```

```python
p.add(so.Dots(), so.KDE(gridsize=100))
```

```python
p.add(so.Dots(), so.KDE(gridsize=None))
```

```python
p.add(so.Area(), so.KDE(), color="species")
```

```python
p.add(so.Area(), so.KDE(common_norm=False), color="species")
```

```python
(
    p.facet("sex")
    .add(so.Area(), so.KDE(common_norm=["col"]), color="species")
)
```

```python
p.add(so.Area(), so.KDE(), so.Stack(), color="sex")
```

```python
p.add(so.Line(), so.KDE(cumulative=True))
```
