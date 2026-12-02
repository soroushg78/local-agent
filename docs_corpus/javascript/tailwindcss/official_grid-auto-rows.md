# grid-auto-rows

Utilities for controlling the size of implicitly-created grid rows.

| Utility Class | CSS Properties |
|:---|:---|
| `auto-rows-auto` | `grid-auto-rows: auto;` |
| `auto-rows-min` | `grid-auto-rows: min-content;` |
| `auto-rows-max` | `grid-auto-rows: max-content;` |
| `auto-rows-fr` | `grid-auto-rows: minmax(0, 1fr);` |
| `auto-rows-` | `grid-auto-rows: calc(var(--spacing) * );` |
| `auto-rows-(<custom-property>)` | `grid-auto-rows: var(<custom-property>);` |
| `auto-rows-[]` | `grid-auto-rows: ;` |

## Examples

### Basic example

Use utilities like `auto-rows-min` and `auto-rows-max` to control the size of implicitly-created grid rows:

```html
<!-- [!code classes:auto-rows-max] -->
<div class="grid grid-flow-row auto-rows-max">
  <div>01</div>
  <div>02</div>
  <div>03</div>
</div>
```

### Using a custom value

### Responsive design

<ResponsiveDesign
  property="grid-auto-rows"
  defaultClass="grid grid-flow-row auto-rows-max"
  featuredClass="auto-rows-min"
/>
