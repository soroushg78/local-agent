# min-block-size

Utilities for setting the minimum block size of an element.

| Utility Class | CSS Properties |
|:---|:---|
| `min-block-` | `min-block-size: calc(var(--spacing) * );` |
| `min-block-` | `min-block-size: calc( * 100%);` |
| `min-block-px` | `min-block-size: 1px;` |
| `min-block-full` | `min-block-size: 100%;` |
| `min-block-screen` | `min-block-size: 100vh;` |
| `min-block-dvh` | `min-block-size: 100dvh;` |
| `min-block-dvw` | `min-block-size: 100dvw;` |
| `min-block-lvh` | `min-block-size: 100lvh;` |
| `min-block-lvw` | `min-block-size: 100lvw;` |
| `min-block-svw` | `min-block-size: 100svw;` |
| `min-block-svh` | `min-block-size: 100svh;` |
| `min-block-auto` | `min-block-size: auto;` |
| `min-block-min` | `min-block-size: min-content;` |
| `min-block-max` | `min-block-size: max-content;` |
| `min-block-fit` | `min-block-size: fit-content;` |
| `min-block-lh` | `min-block-size: 1lh;` |
| `min-block-(<custom-property>)` | `min-block-size: var(<custom-property>);` |
| `min-block-[]` | `min-block-size: ;` |

## Examples

### Basic example

Use `min-block-` utilities like `min-block-24` and `min-block-64` to set an element to a fixed minimum block size based on the spacing scale:

  {
    
      
        
        
          min-block-96
        
        
          min-block-80
        
        
          min-block-64
        
        
          min-block-48
        
        
          min-block-40
        
        
          min-block-32
        
      
    
  }

```html
<!-- [!code classes:min-block-80,min-block-64,min-block-48,min-block-40,min-block-32,min-block-24] -->
<div class="block-20 ...">
  <div class="min-block-80 ...">min-block-80</div>
  <div class="min-block-64 ...">min-block-64</div>
  <div class="min-block-48 ...">min-block-48</div>
  <div class="min-block-40 ...">min-block-40</div>
  <div class="min-block-32 ...">min-block-32</div>
</div>
```

### Using a percentage

Use `min-block-full` or `min-block-` utilities like `min-block-1/2`, and `min-block-2/5` to give an element a percentage-based minimum block size:

  {
    
      
        
        
          min-block-full
        
      
      
        
        
          min-block-9/10
        
      
      
        
        
          min-block-3/4
        
      
      
        
        
          min-block-1/2
        
      
      
        
        
          min-block-1/3
        
      
    
  }

```html
<!-- [!code classes:min-block-9/10,min-block-3/4,min-block-1/2,min-block-1/3,min-block-full] -->
<div class="min-block-full ...">min-block-full</div>
<div class="min-block-9/10 ...">min-block-9/10</div>
<div class="min-block-3/4 ...">min-block-3/4</div>
<div class="min-block-1/2 ...">min-block-1/2</div>
<div class="min-block-1/3 ...">min-block-1/3</div>
```

### Using a custom value

### Responsive design

## Customizing your theme
