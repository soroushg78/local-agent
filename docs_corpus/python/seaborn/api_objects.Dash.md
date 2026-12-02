```python
import seaborn.objects as so
from seaborn import load_dataset
penguins = load_dataset("penguins")
```

```python
p = so.Plot(penguins, "species", "body_mass_g", color="sex")
p.add(so.Dash())
```

```python
p.add(so.Dash(alpha=.5), linewidth="flipper_length_mm")
```

```python
p.add(so.Dash(width=.5))
```

```python
p.add(so.Dash(), so.Dodge())
```

```python
(
    p
    .add(so.Dash(), so.Agg(), so.Dodge())
    .add(so.Dots(), so.Dodge(), so.Jitter())
)
```

```python
(
    so.Plot(
        penguins["body_mass_g"],
        penguins["flipper_length_mm"].round(-1),
    )
    .add(so.Dash(), orient="y")
)
```
