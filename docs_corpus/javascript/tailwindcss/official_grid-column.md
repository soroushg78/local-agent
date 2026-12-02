# grid-column

Utilities for controlling how elements are sized and placed across grid columns.

| Utility Class | CSS Properties |
|:---|:---|
| `col-span-` | `grid-column: span  / span ;` |
| `col-span-full` | `grid-column: 1 / -1;` |
| `col-span-(<custom-property>)` | `grid-column: span var(<custom-property>) / span var(<custom-property>);` |
| `col-span-[]` | `grid-column: span  / span ;` |
| `col-start-` | `grid-column-start: ;` |
| `-col-start-` | `grid-column-start: calc( * -1);` |
| `col-start-auto` | `grid-column-start: auto;` |
| `col-start-(<custom-property>)` | `grid-column-start: var(<custom-property>);` |
| `col-start-[]` | `grid-column-start: ;` |
| `col-end-` | `grid-column-end: ;` |
| `-col-end-` | `grid-column-end: calc( * -1);` |
| `col-end-auto` | `grid-column-end: auto;` |
| `col-end-(<custom-property>)` | `grid-column-end: var(<custom-property>);` |
| `col-end-[]` | `grid-column-end: ;` |
| `col-auto` | `grid-column: auto;` |
| `col-` | `grid-column: ;` |
| `-col-` | `grid-column: calc( * -1);` |
| `col-(<custom-property>)` | `grid-column: var(<custom-property>);` |
| `col-[]` | `grid-column: ;` |

## Examples

### Spanning columns

Use `col-span-` utilities like `col-span-2` and `col-span-4` to make an element span _n_ columns:

  {
    
      
      
        01
        02
        03
        04
        05
        06
        07
      
    
  }

```html
<!-- [!code classes:col-span-2] -->
<div class="grid grid-cols-3 gap-4">
  <div class="...">01</div>
  <div class="...">02</div>
  <div class="...">03</div>
  <div class="col-span-2 ...">04</div>
  <div class="...">05</div>
  <div class="...">06</div>
  <div class="col-span-2 ...">07</div>
</div>
```

### Starting and ending lines

Use `col-start-` or `col-end-` utilities like `col-start-2` and `col-end-3` to make an element start or end at the _nth_ grid line:

  {
    
      
      01
      
      02
      
      
      03
      04
    
  }

```html
<!-- [!code classes:col-start-1,col-start-2,col-end-3,col-end-7] -->
<div class="grid grid-cols-6 gap-4">
  <div class="col-span-4 col-start-2 ...">01</div>
  <div class="col-start-1 col-end-3 ...">02</div>
  <div class="col-span-2 col-end-7 ...">03</div>
  <div class="col-start-1 col-end-7 ...">04</div>
</div>
```

These can also be combined with the `col-span-` utilities to span a specific number of columns.

### Using a custom value

<UsingACustomValue
  utilities={["col", "col-span", "col-start", "col-end"]}
  variable="columns"
  name="grid column size and location"
  value="16_/_span_16"
/>

### Responsive design

<ResponsiveDesign
  properties={["grid-column", "grid-column-start", "grid-column-end"]}
  defaultClass="col-span-2"
  featuredClass="col-span-6"
/>
