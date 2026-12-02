# stroke-width

Utilities for styling the stroke width of SVG elements.

| Utility Class | CSS Properties |
|:---|:---|
| `stroke-` | `stroke-width: ;` |
| `stroke-(length:<custom-property>)` | `stroke-width: var(<custom-property>);` |
| `stroke-[]` | `stroke-width: ;` |

## Examples

### Basic example

Use `stroke-` utilities like `stroke-1` and `stroke-2` to set the stroke width of an SVG:

  {
    
      <svg
        className="stroke-indigo-500 stroke-1"
        width="48"
        height="48"
        viewBox="0 0 48 48"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
      >
        
        
        
        
      
      <svg
        className="stroke-indigo-500 stroke-2"
        width="48"
        height="48"
        viewBox="0 0 48 48"
        fill="none"
        xmlns="http://www.w3.org/2000/svg"
      >
        
        
        
        
      
    
  }

```html
<!-- [!code classes:stroke-1,stroke-2] -->
<svg class="stroke-1 ..."></svg>
<svg class="stroke-2 ..."></svg>
```

This can be useful for styling icon sets like [Heroicons](https://heroicons.com).

### Using a custom value

### Responsive design
