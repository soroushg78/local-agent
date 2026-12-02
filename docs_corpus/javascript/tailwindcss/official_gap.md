# gap

Utilities for controlling gutters between grid and flexbox items.

| Utility Class | CSS Properties |
|:---|:---|
| `gap-` | `gap: calc(var(--spacing) * );` |
| `gap-px` | `gap: 1px;` |
| `gap-(<custom-property>)` | `gap: var(<custom-property>);` |
| `gap-[]` | `gap: ;` |
| `gap-x-` | `column-gap: calc(var(--spacing) * );` |
| `gap-x-px` | `column-gap: 1px;` |
| `gap-x-(<custom-property>)` | `column-gap: var(<custom-property>);` |
| `gap-x-[]` | `column-gap: ;` |
| `gap-y-` | `row-gap: calc(var(--spacing) * );` |
| `gap-y-px` | `row-gap: 1px;` |
| `gap-y-(<custom-property>)` | `row-gap: var(<custom-property>);` |
| `gap-y-[]` | `row-gap: ;` |

## Examples

### Basic example

Use `gap-` utilities like `gap-2` and `gap-4` to change the gap between both rows and columns in grid and flexbox layouts:

  {
    
      
      
        01
        02
        03
        04
      
    
  }

```html
<!-- [!code classes:gap-4] -->
<div class="grid grid-cols-2 gap-4">
  <div>01</div>
  <div>02</div>
  <div>03</div>
  <div>04</div>
</div>
```

### Changing row and column gaps independently

Use `gap-x-` or `gap-y-` utilities like `gap-x-8` and `gap-y-4` to change the gap between columns and rows independently:

  {
    
      
      
        01
        02
        03
        04
        05
        06
      
    
  }

```html
<!-- [!code classes:gap-x-8,gap-y-4] -->
<div class="grid grid-cols-3 gap-x-8 gap-y-4">
  <div>01</div>
  <div>02</div>
  <div>03</div>
  <div>04</div>
  <div>05</div>
  <div>06</div>
</div>
```

### Using a custom value

### Responsive design
