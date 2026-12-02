```python
import seaborn.objects as so
from seaborn import load_dataset
penguins = load_dataset("penguins")
```

```python
(
    so.Plot(penguins, "species", "body_mass_g")
    .add(so.Dots(), so.Jitter())
)
```

```python
(
    so.Plot(penguins, "species", "body_mass_g")
    .add(so.Dots(), so.Jitter(.5))
)
```

```python
(
    so.Plot(penguins, "body_mass_g", "species")
    .add(so.Dots(), so.Jitter(.5))
)
```

```python
(
    so.Plot(penguins["body_mass_g"].round(-3), penguins["flipper_length_mm"])
    .add(so.Dots(), so.Jitter())
)
```

```python
(
    so.Plot(penguins["body_mass_g"].round(-3), penguins["flipper_length_mm"])
    .add(so.Dots(), so.Jitter(x=100))
)
```

```python
(
    so.Plot(
        penguins["body_mass_g"].round(-3),
        penguins["flipper_length_mm"].round(-1),
    )
    .add(so.Dots(), so.Jitter(x=200, y=5))
)
```
