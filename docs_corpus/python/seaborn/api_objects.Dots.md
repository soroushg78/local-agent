```python
import seaborn.objects as so
from seaborn import load_dataset
mpg = load_dataset("mpg")
```

```python
p1 = so.Plot(mpg, "horsepower", "mpg")
p1.add(so.Dots())
```

```python
p1.add(so.Dots(), color="origin")
```

```python
(
    p1.add(so.Dots(fillalpha=.5), color="origin", fillcolor="weight")
    .scale(fillcolor="binary")
)
```

```python
p1.add(so.Dots(stroke=1), marker="origin").scale(marker=["o", "x", (6, 2, 1)])
```

```python
(
    so.Plot(mpg, "horsepower", "origin")
    .add(so.Dots(), so.Jitter(.25))
)
```
