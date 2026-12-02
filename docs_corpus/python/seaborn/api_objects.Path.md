```python
import seaborn.objects as so
from seaborn import load_dataset
healthexp = load_dataset("healthexp").sort_values(["Country", "Year"])
```

```python
p = so.Plot(healthexp, "Spending_USD", "Life_Expectancy", color="Country")
p.add(so.Path())
```

```python
p.add(so.Path(marker="o", pointsize=2, linewidth=.75, fillcolor="w"))
```
