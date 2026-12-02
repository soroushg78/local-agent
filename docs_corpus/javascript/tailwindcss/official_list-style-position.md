# list-style-position

Utilities for controlling the position of bullets and numbers in lists.

| Utility Class | CSS Properties |
|:---|:---|
| `list-inside` | `list-style-position: inside;` |
| `list-outside` | `list-style-position: outside;` |

## Examples

### Basic example

Use utilities like `list-inside` and `list-outside` to control the position of the markers and text indentation in a list:

  {
    
      
        
        list-inside
        
          5 cups chopped Porcini mushrooms
          1/2 cup of olive oil
          3lb of celery
        
      
      
        
        list-outside
        
          5 cups chopped Porcini mushrooms
          1/2 cup of olive oil
          3lb of celery
        
      
    
  }

```html
<!-- [!code classes:list-inside] -->
<ul class="list-inside">
  <li>5 cups chopped Porcini mushrooms</li>
  <!-- ... -->
</ul>

<!-- [!code classes:list-outside] -->
<ul class="list-outside">
  <li>5 cups chopped Porcini mushrooms</li>
  <!-- ... -->
</ul>
```

### Responsive design
