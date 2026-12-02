```python
import seaborn as sns
sns.set_theme(style="ticks")
```

```python
penguins = sns.load_dataset("penguins")
sns.pairplot(penguins)
```

```python
sns.pairplot(penguins, hue="species")
```

```python
sns.pairplot(penguins, hue="species", diag_kind="hist")
```

```python
sns.pairplot(penguins, kind="kde")
```

```python
sns.pairplot(penguins, kind="hist")
```

```python
sns.pairplot(penguins, hue="species", markers=["o", "s", "D"])
```

```python
sns.pairplot(penguins, height=1.5)
```

```python
sns.pairplot(
    penguins,
    x_vars=["bill_length_mm", "bill_depth_mm", "flipper_length_mm"],
    y_vars=["bill_length_mm", "bill_depth_mm"],
)
```

```python
sns.pairplot(penguins, corner=True)
```

```python
sns.pairplot(
    penguins,
    plot_kws=dict(marker="+", linewidth=1),
    diag_kws=dict(fill=False),
)
```

```python
g = sns.pairplot(penguins, diag_kind="kde")
g.map_lower(sns.kdeplot, levels=4, color=".2")
```
