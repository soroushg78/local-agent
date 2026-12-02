# flex-shrink

Utilities for controlling how flex items shrink.

| Utility Class | CSS Properties |
|:---|:---|
| `shrink` | `flex-shrink: 1;` |
| `shrink-` | `flex-shrink: ;` |
| `shrink-[]` | `flex-shrink: ;` |
| `shrink-(<custom-property>)` | `flex-shrink: var(<custom-property>);` |

## Examples

### Allowing flex items to shrink

Use `shrink` to allow a flex item to shrink if needed:

  {
    
      
      
        
          01
        
        02
        
          03
        
      
    
  }

```html
<!-- [!code classes:shrink] -->
<div class="flex ...">
  <div class="h-14 w-14 flex-none ...">01</div>
  <div class="h-14 w-64 shrink ...">02</div>
  <div class="h-14 w-14 flex-none ...">03</div>
</div>
```

### Preventing items from shrinking

Use `shrink-0` to prevent a flex item from shrinking:

  {
    
      
      
        
          01
        
        02
        
          03
        
      
    
  }

```html
<!-- [!code classes:shrink-0] -->
<div class="flex ...">
  <div class="h-16 flex-1 ...">01</div>
  <div class="h-16 w-32 shrink-0 ...">02</div>
  <div class="h-16 flex-1 ...">03</div>
</div>
```

### Using a custom value

### Responsive design
