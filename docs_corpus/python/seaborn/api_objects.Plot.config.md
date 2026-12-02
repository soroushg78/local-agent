```python
import seaborn.objects as so
```

```python
so.Plot.config.theme["axes.facecolor"] = "white"
```

```python
from seaborn import axes_style
so.Plot.config.theme.update(axes_style("whitegrid"))
```

```python
import matplotlib as mpl
so.Plot.config.theme.update(mpl.rcParams)
```

```python
so.Plot.config.theme.reset()
```

```python
so.Plot.config.display["format"] = "svg"
```

```python
so.Plot.config.display["hidpi"] = False
```

```python
so.Plot.config.display["scaling"] = 0.7
```
