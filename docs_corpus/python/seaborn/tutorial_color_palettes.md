```python
import numpy as np
import matplotlib as mpl
import seaborn as sns
import matplotlib.pyplot as plt
sns.set_theme(style="white", rc={"xtick.major.pad": 1, "ytick.major.pad": 1})
```

```python
%matplotlib inline
np.random.seed(sum(map(ord, "palettes")))
```

```python
# Add colormap display methods to matplotlib colormaps.
# These are forthcoming in matplotlib 3.4, but, the matplotlib display
# method includes the colormap name, which is redundant.
def _repr_png_(self):
    """Generate a PNG representation of the Colormap."""
    import io
    from PIL import Image
    import numpy as np
    IMAGE_SIZE = (400, 50)
    X = np.tile(np.linspace(0, 1, IMAGE_SIZE[0]), (IMAGE_SIZE[1], 1))
    pixels = self(X, bytes=True)
    png_bytes = io.BytesIO()
    Image.fromarray(pixels).save(png_bytes, format='png')
    return png_bytes.getvalue()
    
def _repr_html_(self):
    """Generate an HTML representation of the Colormap."""
    import base64
    png_bytes = self._repr_png_()
    png_base64 = base64.b64encode(png_bytes).decode('ascii')
    return ('<img ' +
            'alt="' + self.name + ' color map" ' +
            'title="' + self.name + '"' +
            'src="data:image/png;base64,' + png_base64 + '">')
    
import matplotlib as mpl
mpl.colors.Colormap._repr_png_ = _repr_png_
mpl.colors.Colormap._repr_html_ = _repr_html_
```

```python
sns.husl_palette(8, s=.7)
```

```python
c = sns.color_palette("muted")[0]
sns.blend_palette([sns.desaturate(c, 0), c], 8)
```

```python
sns.blend_palette([".1", c, ".95"], 8)
```

```python
n = 45
rng = np.random.default_rng(200)
x = rng.uniform(0, 1, n * 2)
y = rng.uniform(0, 1, n * 2)
a = np.concatenate([np.zeros(n * 2 - 10), np.ones(10)])

f, axs = plt.subplots(1, 2, figsize=(7, 3.5), sharey=True, sharex=True)

sns.scatterplot(
    x=x[::2], y=y[::2], style=a[::2], size=a[::2], legend=False,
    markers=["o", (3, 1, 1)], sizes=[70, 140], ax=axs[0],
)

sns.scatterplot(
    x=x[1::2], y=y[1::2], style=a[1::2], size=a[1::2], hue=a[1::2], legend=False,
    markers=["o", (3, 1, 1)], sizes=[70, 140], ax=axs[1],
)

f.tight_layout(w_pad=2)
```

```python
b = np.tile(np.arange(10), n // 5)

f, axs = plt.subplots(1, 2, figsize=(7, 3.5), sharey=True, sharex=True)

sns.scatterplot(
    x=x[::2], y=y[::2], hue=b[::2],
    legend=False, palette="muted", s=70, ax=axs[0],
)

sns.scatterplot(
    x=x[1::2], y=y[1::2], hue=b[1::2],
    legend=False, palette="blend:.75,C0", s=70, ax=axs[1],
)

f.tight_layout(w_pad=2)
```

```python
penguins = sns.load_dataset("penguins")

f, axs = plt.subplots(1, 2, figsize=(7, 4.25), sharey=True, sharex=True)

sns.histplot(
    data=penguins, x="bill_length_mm", y="bill_depth_mm",
    binwidth=(3, .75), cmap="hls", ax=axs[0],
    cbar=True, cbar_kws=dict(orientation="horizontal", pad=.1),
)
axs[0].set(xlabel="", ylabel="")

sns.histplot(
    data=penguins, x="bill_length_mm", y="bill_depth_mm",
    binwidth=(3, .75), cmap="flare_r", ax=axs[1],
    cbar=True, cbar_kws=dict(orientation="horizontal", pad=.1),
)
axs[1].set(xlabel="", ylabel="")

f.tight_layout(w_pad=3)
```

```python
sns.color_palette()
```

```python
sns.color_palette("tab10")
```

```python
import io
from IPython.display import SVG
f = mpl.figure.Figure(figsize=(6, 6))

ax_locs = dict(
    deep=(.4, .4),
    bright=(.8, .8),
    muted=(.49, .71),
    dark=(.8, .2),
    pastel=(.2, .8),
    colorblind=(.71, .49),
)

s = .35

for pal, (x, y) in ax_locs.items():
    ax = f.add_axes([x - s / 2, y - s / 2, s, s])
    ax.pie(np.ones(10),
           colors=sns.color_palette(pal, 10),
           counterclock=False, startangle=180,
           wedgeprops=dict(linewidth=1, edgecolor="w"))
    f.text(x, y, pal, ha="center", va="center", size=14,
           bbox=dict(facecolor="white", alpha=0.85, boxstyle="round,pad=0.2"))

f.text(.1, .05, "Saturation", size=18, ha="left", va="center",
       bbox=dict(facecolor="white", edgecolor="w"))
f.text(.05, .1, "Luminance", size=18, ha="center", va="bottom", rotation=90,
       bbox=dict(facecolor="white", edgecolor="w"))

ax = f.add_axes([0, 0, 1, 1])
ax.set_axis_off()
ax.arrow(.15, .05, .4, 0, width=.002, head_width=.015, color=".15")
ax.arrow(.05, .15, 0, .4, width=.002, head_width=.015, color=".15")
ax.set(xlim=(0, 1), ylim=(0, 1))
f.savefig(svg:=io.StringIO(), format="svg")
SVG(svg.getvalue())
```

```python
sns.color_palette("hls", 8)
```

```python
sns.color_palette("husl", 8)
```

```python
sns.color_palette("Set2")
```

```python
sns.color_palette("Paired")
```

```python
sns.color_palette("rocket", as_cmap=True)
```

```python
sns.color_palette("mako", as_cmap=True)
```

```python
sns.color_palette("flare", as_cmap=True)
```

```python
sns.color_palette("crest", as_cmap=True)
```

```python
sns.color_palette("magma", as_cmap=True)
```

```python
sns.color_palette("viridis", as_cmap=True)
```

```python
sns.color_palette("rocket_r", as_cmap=True)
```

```python
sns.color_palette("rocket")
```

```python
sns.color_palette("cubehelix", as_cmap=True)
```

```python
sns.cubehelix_palette(as_cmap=True)
```

```python
sns.cubehelix_palette(start=.5, rot=-.5, as_cmap=True)
```

```python
sns.cubehelix_palette(start=.5, rot=-.75, as_cmap=True)
```

```python
sns.cubehelix_palette(start=2, rot=0, dark=0, light=.95, reverse=True, as_cmap=True)
```

```python
sns.color_palette("ch:start=.2,rot=-.3", as_cmap=True)
```

```python
sns.color_palette("ch:s=-.2,r=.6", as_cmap=True)
```

```python
sns.light_palette("seagreen", as_cmap=True)
```

```python
sns.dark_palette("#69d", reverse=True, as_cmap=True)
```

```python
sns.color_palette("light:b", as_cmap=True)
```

```python
sns.color_palette("dark:salmon_r", as_cmap=True)
```

```python
sns.color_palette("Blues", as_cmap=True)
```

```python
sns.color_palette("YlOrBr", as_cmap=True)
```

```python
sns.color_palette("vlag", as_cmap=True)
```

```python
sns.color_palette("icefire", as_cmap=True)
```

```python
sns.diverging_palette(220, 20, as_cmap=True)
```

```python
sns.diverging_palette(145, 300, s=60, as_cmap=True)
```

```python
sns.diverging_palette(250, 30, l=65, center="dark", as_cmap=True)
```

```python
sns.color_palette("Spectral", as_cmap=True)
```

```python
sns.color_palette("coolwarm", as_cmap=True)
```
