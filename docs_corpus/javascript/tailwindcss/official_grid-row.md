# grid-row

Utilities for controlling how elements are sized and placed across grid rows.

| Utility Class | CSS Properties |
|:---|:---|
| `row-span-` | `grid-row: span  / span ;` |
| `row-span-full` | `grid-row: 1 / -1;` |
| `row-span-(<custom-property>)` | `grid-row: span var(<custom-property>) / span var(<custom-property>);` |
| `row-span-[]` | `grid-row: span  / span ;` |
| `row-start-` | `grid-row-start: ;` |
| `-row-start-` | `grid-row-start: calc( * -1);` |
| `row-start-auto` | `grid-row-start: auto;` |
| `row-start-(<custom-property>)` | `grid-row-start: var(<custom-property>);` |
| `row-start-[]` | `grid-row-start: ;` |
| `row-end-` | `grid-row-end: ;` |
| `-row-end-` | `grid-row-end: calc( * -1);` |
| `row-end-auto` | `grid-row-end: auto;` |
| `row-end-(<custom-property>)` | `grid-row-end: var(<custom-property>);` |
| `row-end-[]` | `grid-row-end: ;` |
| `row-auto` | `grid-row: auto;` |
| `row-` | `grid-row: ;` |
| `-row-` | `grid-row: calc( * -1);` |
| `row-(<custom-property>)` | `grid-row: var(<custom-property>);` |
| `row-[]` | `grid-row: ;` |

## Examples

### Spanning rows

Use `row-span-` utilities like `row-span-2` and `row-span-4` to make an element span _n_ rows:

  {
    
      
      
        01
        
          02
        
        03
      
    
  }

```html
<!-- [!code classes:row-span-2,row-span-3] -->
<div class="grid grid-flow-col grid-rows-3 gap-4">
  <div class="row-span-3 ...">01</div>
  <div class="col-span-2 ...">02</div>
  <div class="col-span-2 row-span-2 ...">03</div>
</div>
```

### Starting and ending lines

Use `row-start-` or `row-end-` utilities like `row-start-2` and `row-end-3` to make an element start or end at the _nth_ grid line:

  {
    
      
      
        01
        02
        03
      
    
  }

```html
<!-- [!code classes:row-start-1,row-start-2,row-end-3,row-end-4] -->
<div class="grid grid-flow-col grid-rows-3 gap-4">
  <div class="row-span-2 row-start-2 ...">01</div>
  <div class="row-span-2 row-end-3 ...">02</div>
  <div class="row-start-1 row-end-4 ...">03</div>
</div>
```

These can also be combined with the `row-span-` utilities to span a specific number of rows.

### Using a custom value

<UsingACustomValue
  utilities={["row", "row-span", "row-start", "row-end"]}
  variable="rows"
  name="grid row size and location"
  value="span_16_/_span_16"
/>

### Responsive design

<ResponsiveDesign
  properties={["grid-row", "grid-row-start", "grid-row-end"]}
  defaultClass="row-span-3"
  featuredClass="row-span-4"
/>
