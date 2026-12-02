```python
import seaborn.objects as so
from seaborn import load_dataset
penguins = load_dataset("penguins")
```

```python
p = (
    so.Plot(penguins, x="bill_length_mm", y="bill_depth_mm")
    .facet(col="species", row="sex")
    .add(so.Dots())
)
p
```

```python
p.share(x=False, y=False)
```

It's also possible to share only across rows or columns:

```python
p.share(x="col", y="row")
```

```python
(
    so.Plot(penguins, y="flipper_length_mm")
    .pair(x=["bill_length_mm", "bill_depth_mm"])
    .add(so.Dots())
    .share(x=True)
)
```
