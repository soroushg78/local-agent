# border-collapse

Utilities for controlling whether table borders should collapse or be separated.

| Utility Class | CSS Properties |
|:---|:---|
| `border-collapse` | `border-collapse: collapse;` |
| `border-separate` | `border-collapse: separate;` |

## Examples

### Collapsing table borders

Use the `border-collapse` utility to combine adjacent cell borders into a single border when possible:

  {
    
      
        
          
            
              State
            
            
              City
            
          
        
        
          
            
              Indiana
            
            
              Indianapolis
            
          
          
            Ohio
            
              Columbus
            
          
          
            
              Michigan
            
            
              Detroit
            
          
        
      
    
  }

```html
<!-- [!code classes:border-collapse] -->
<table class="border-collapse border border-gray-400 ...">
  <thead>
    <tr>
      <th class="border border-gray-300 ...">State</th>
      <th class="border border-gray-300 ...">City</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="border border-gray-300 ...">Indiana</td>
      <td class="border border-gray-300 ...">Indianapolis</td>
    </tr>
    <tr>
      <td class="border border-gray-300 ...">Ohio</td>
      <td class="border border-gray-300 ...">Columbus</td>
    </tr>
    <tr>
      <td class="border border-gray-300 ...">Michigan</td>
      <td class="border border-gray-300 ...">Detroit</td>
    </tr>
  </tbody>
</table>
```

Note that this includes collapsing borders on the top-level `` tag.

### Separating table borders

Use the `border-separate` utility to force each cell to display its own separate borders:

  {
    
      
        
          
            
              State
            
            
              City
            
          
        
        
          
            
              Indiana
            
            
              Indianapolis
            
          
          
            Ohio
            
              Columbus
            
          
          
            
              Michigan
            
            
              Detroit
            
          
        
      
    
  }

```html
<!-- [!code classes:border-separate] -->
<table class="border-separate border border-gray-400 ...">
  <thead>
    <tr>
      <th class="border border-gray-300 ...">State</th>
      <th class="border border-gray-300 ...">City</th>
    </tr>
  </thead>
  <tbody>
    <tr>
      <td class="border border-gray-300 ...">Indiana</td>
      <td class="border border-gray-300 ...">Indianapolis</td>
    </tr>
    <tr>
      <td class="border border-gray-300 ...">Ohio</td>
      <td class="border border-gray-300 ...">Columbus</td>
    </tr>
    <tr>
      <td class="border border-gray-300 ...">Michigan</td>
      <td class="border border-gray-300 ...">Detroit</td>
    </tr>
  </tbody>
</table>
```

### Responsive design

<ResponsiveDesign
  element="table"
  property="border-collapse"
  defaultClass="border-collapse"
  featuredClass="border-separate"
/>
