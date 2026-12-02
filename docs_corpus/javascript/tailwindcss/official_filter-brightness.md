# filter: brightness()

Utilities for applying brightness filters to an element.

| Utility Class | CSS Properties |
|:---|:---|
| `brightness-` | `filter: brightness(%);` |
| `brightness-(<custom-property>)` | `filter: brightness(var(<custom-property>));` |
| `brightness-[]` | `filter: brightness();` |

## Examples

### Basic example

Use utilities like `brightness-50` and `brightness-100` to control an element's brightness:

  {
    
      
        
          
            
              brightness-50
            
            
              <img
                className="size-24 rounded-lg object-cover"
                src="https://images.unsplash.com/photo-1554629947-334ff61d85dc?ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&h=1000&q=90"
              />
              
            
          
          
            
              brightness-100
            
            
              <img
                className="size-24 rounded-lg object-cover"
                src="https://images.unsplash.com/photo-1554629947-334ff61d85dc?ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&h=1000&q=90"
              />
              
            
          
          
            
              brightness-125
            
            
              <img
                className="size-24 rounded-lg object-cover"
                src="https://images.unsplash.com/photo-1554629947-334ff61d85dc?ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&h=1000&q=90"
              />
              
            
          
          
            
              brightness-200
            
            
              <img
                className="size-24 rounded-lg object-cover"
                src="https://images.unsplash.com/photo-1554629947-334ff61d85dc?ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&h=1000&q=90"
              />
              
            
          
        
      
    
  }

```html
<!-- [!code classes:brightness-50,brightness-100,brightness-125,brightness-200] -->
<img class="brightness-50 ..." src="/img/mountains.jpg" />
<img class="brightness-100 ..." src="/img/mountains.jpg" />
<img class="brightness-125 ..." src="/img/mountains.jpg" />
<img class="brightness-200 ..." src="/img/mountains.jpg" />
```

### Using a custom value

### Responsive design

<ResponsiveDesign
  element="img"
  elementAttributes={{ src: "/img/mountains.jpg" }}
  property="filter: brightness()"
  defaultClass="brightness-110"
  featuredClass="brightness-150"
/>
