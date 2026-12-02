# background-origin

Utilities for controlling how an element

"Utilities for controlling how an element's background is positioned relative to borders, padding, and content.";

| Utility Class | CSS Properties |
|:---|:---|
| `bg-origin-border` | `background-origin: border-box;` |
| `bg-origin-padding` | `background-origin: padding-box;` |
| `bg-origin-content` | `background-origin: content-box;` |

## Examples

### Basic example

Use the `bg-origin-border`, `bg-origin-padding`, and `bg-origin-content` utilities to control where an element's background is rendered:

  {
    
      
        
          
            bg-origin-border
          
          
        
        
          
            bg-origin-padding
          
          
        
        
          
            bg-origin-content
          
          
        
      
    
  }

```html
<!-- [!code classes:bg-origin-border,bg-origin-padding,bg-origin-content] -->
<div class="border-4 bg-[url(/img/mountains.jpg)] bg-origin-border p-3 ..."></div>
<div class="border-4 bg-[url(/img/mountains.jpg)] bg-origin-padding p-3 ..."></div>
<div class="border-4 bg-[url(/img/mountains.jpg)] bg-origin-content p-3 ..."></div>
```

### Responsive design
