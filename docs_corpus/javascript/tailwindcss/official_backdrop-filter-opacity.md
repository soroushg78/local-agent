# backdrop-filter: opacity()

Utilities for applying backdrop opacity filters to an element.

| Utility Class | CSS Properties |
|:---|:---|
| `backdrop-opacity-` | `backdrop-filter: opacity(%);` |
| `backdrop-opacity-(<custom-property>)` | `backdrop-filter: opacity(var(<custom-property>));` |
| `backdrop-opacity-[]` | `backdrop-filter: opacity();` |

## Examples

### Basic example

Use utilities like `backdrop-opacity-50` and `backdrop-opacity-75` to control the opacity of all the backdrop filters applied to an element:

  {
    
      
        
          
            backdrop-opacity-10
          
          
            
            <img
              className="object-coveryea size-32 rounded-lg"
              src="https://images.unsplash.com/photo-1554629947-334ff61d85dc?ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&h=1000&q=90"
            />
            
          
        
        
          
            backdrop-opacity-60
          
          
            
            <img
              className="object-coveryea size-32 rounded-lg"
              src="https://images.unsplash.com/photo-1554629947-334ff61d85dc?ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&h=1000&q=90"
            />
            
          
        
        
          
            backdrop-opacity-95
          
          
            
            <img
              className="object-coveryea size-32 rounded-lg"
              src="https://images.unsplash.com/photo-1554629947-334ff61d85dc?ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&h=1000&q=90"
            />
            
          
        
      
    
  }

```html
<!-- [!code classes:backdrop-opacity-10,backdrop-opacity-60,backdrop-opacity-95] -->
<div class="bg-[url(/img/mountains.jpg)]">
  <div class="bg-white/30 backdrop-invert backdrop-opacity-10 ..."></div>
</div>
<div class="bg-[url(/img/mountains.jpg)]">
  <div class="bg-white/30 backdrop-invert backdrop-opacity-60 ..."></div>
</div>
<div class="bg-[url(/img/mountains.jpg)]">
  <div class="bg-white/30 backdrop-invert backdrop-opacity-95 ..."></div>
</div>
```

### Using a custom value

<UsingACustomValue
  utility="backdrop-opacity"
  value=".15"
  name="backdrop filter opacity"
  variable="backdrop-filter-opacity"
/>

### Responsive design

<ResponsiveDesign
  property="backdrop-filter: opacity()"
  defaultClass="backdrop-opacity-100"
  featuredClass="backdrop-opacity-60"
/>
