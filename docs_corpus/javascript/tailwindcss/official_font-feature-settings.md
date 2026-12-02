# font-feature-settings

Utilities for controlling advanced typographic features.

| Utility Class | CSS Properties |
|:---|:---|
| `font-features-[]` | `font-feature-settings: ;` |
| `font-features-(<custom-property>)` | `font-feature-settings: var(<custom-property>);` |

## Examples

### Basic example

Use the `font-features-[]` utility to enable OpenType features in fonts that support them:

```html
<!-- [!code classes:font-features-["smcp"]] -->
<p class="font-features-['smcp'] ...">This text uses small caps.</p>
```

### Enabling multiple features

You can enable multiple OpenType features by separating them with commas:

```html
<!-- [!code classes:font-features-["smcp","onum"]] -->
<p class="font-features-['smcp','onum'] ...">This text uses small caps and oldstyle numbers.</p>
```

### Using CSS variables

Use the `font-features-(<custom-property>)` syntax to apply font feature settings from a CSS variable:

```html
<!-- [!code classes:font-features-(--my-features)] -->
<p class="font-features-(--my-features) ...">
  <!-- ... -->
</p>
```

### Responsive design

<ResponsiveDesign
  property="font-feature-settings"
  defaultClass="font-features-['tnum']"
  featuredClass="font-features-['smcp']"
  element="p"
/>
