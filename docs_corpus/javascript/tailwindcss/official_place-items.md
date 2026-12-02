# place-items

Utilities for controlling how items are justified and aligned at the same time.

| Utility Class | CSS Properties |
|:---|:---|
| `place-items-start` | `place-items: start;` |
| `place-items-end` | `place-items: end;` |
| `place-items-end-safe` | `place-items: safe end;` |
| `place-items-center` | `place-items: center;` |
| `place-items-center-safe` | `place-items: safe center;` |
| `place-items-baseline` | `place-items: baseline;` |
| `place-items-stretch` | `place-items: stretch;` |

## Examples

### Start

Use `place-items-start` to place grid items on the start of their grid areas on both axes:

  {
    
      
        
          
          
            01
          
        
        
          
          
            02
          
        
        
          
          
            03
          
        
        
          
          
            04
          
        
        
          
          
            05
          
        
        
          
          
            06
          
        
      
    
  }

```html
<!-- [!code classes:place-items-start] -->
<div class="grid grid-cols-3 place-items-start gap-4 ...">
  <div>01</div>
  <div>02</div>
  <div>03</div>
  <div>04</div>
  <div>05</div>
  <div>06</div>
</div>
```

### End

Use `place-items-end` to place grid items on the end of their grid areas on both axes:

  {
    
      
        
          
          
            01
          
        
        
          
          
            02
          
        
        
          
          
            03
          
        
        
          
          
            04
          
        
        
          
          
            05
          
        
        
          
          
            06
          
        
      
    
  }

```html
<!-- [!code classes:place-items-end] -->
<div class="grid h-56 grid-cols-3 place-items-end gap-4 ...">
  <div>01</div>
  <div>02</div>
  <div>03</div>
  <div>04</div>
  <div>05</div>
  <div>06</div>
</div>
```

### Center

Use `place-items-center` to place grid items on the center of their grid areas on both axes:

  {
    
      
        
          
          
            01
          
        
        
          
          
            02
          
        
        
          
          
            03
          
        
        
          
          
            04
          
        
        
          
          
            05
          
        
        
          
          
            06
          
        
      
    
  }

```html
<!-- [!code classes:place-items-center] -->
<div class="grid h-56 grid-cols-3 place-items-center gap-4 ...">
  <div>01</div>
  <div>02</div>
  <div>03</div>
  <div>04</div>
  <div>05</div>
  <div>06</div>
</div>
```

### Stretch

Use `place-items-stretch` to stretch items along their grid areas on both axes:

  {
    
      
      
        
          01
        
        
          02
        
        
          03
        
        
          04
        
        
          05
        
        
          06
        
      
    
  }

```html
<!-- [!code classes:place-items-stretch] -->
<div class="grid h-56 grid-cols-3 place-items-stretch gap-4 ...">
  <div>01</div>
  <div>02</div>
  <div>03</div>
  <div>04</div>
  <div>05</div>
  <div>06</div>
</div>
```

## Responsive design
