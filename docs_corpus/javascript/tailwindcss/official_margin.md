# margin

Utilities for controlling an element

| Utility Class | CSS Properties |
|:---|:---|
| `m` | `margin` |
| `mx` | `margin-inline` |
| `my` | `margin-block` |
| `ms` | `margin-inline-start` |
| `me` | `margin-inline-end` |
| `mbs` | `margin-block-start` |
| `mbe` | `margin-block-end` |
| `mt` | `margin-top` |
| `mr` | `margin-right` |
| `mb` | `margin-bottom` |
| `ml` | `margin-left` |
| `space-x` | `margin-inline` |
| `space-y` | `margin-block` |

## Examples

### Basic example

Use `m-` utilities like `m-4` and `m-8` to control the margin on all sides of an element:

  {
    
      
        
          
        
        m-8
      
    
  }

```html
<!-- [!code classes:m-8] -->
<div class="m-8 ...">m-8</div>
```

### Adding margin to a single side

Use `mt-`, `mr-`, `mb-`, and `ml-` utilities like `ml-2` and `mt-6` to control the margin on one side of an element:

  {
    
      
        
          
          mt-6
        
      
      
        
          
          mr-4
        
      
      
        
          
          mb-8
        
      
      
        
          
          ml-2
        
      
    
  }

```html
<!-- [!code classes:mt-6,mr-4,mb-8,ml-2] -->
<div class="mt-6 ...">mt-6</div>
<div class="mr-4 ...">mr-4</div>
<div class="mb-8 ...">mb-8</div>
<div class="ml-2 ...">ml-2</div>
```

### Adding horizontal margin

Use `mx-` utilities like `mx-4` and `mx-8` to control the horizontal margin of an element:

  {
    
      
        
          
        
        mx-8
      
    
  }

```html
<!-- [!code classes:mx-8] -->
<div class="mx-8 ...">mx-8</div>
```

### Adding vertical margin

Use `my-` utilities like `my-4` and `my-8` to control the vertical margin of an element:

  {
    
      
        
          
        
        my-8
      
    
  }

```html
<!-- [!code classes:my-8] -->
<div class="my-8 ...">my-8</div>
```

### Using negative values

To use a negative margin value, prefix the class name with a dash to convert it to a negative value:

  {
    
      
        
        -mt-8
      
    
  }

```html
<!-- [!code classes:-mt-8] -->
<div class="h-16 w-36 bg-sky-400 opacity-20 ..."></div>
<div class="-mt-8 bg-sky-300 ...">-mt-8</div>
```

### Using logical properties

Use `ms-` or `me-` utilities like `ms-4` and `me-8` to set the `margin-inline-start` and `margin-inline-end` logical properties:

  {
    
      
        Left-to-right
        
          
          ms-8
        
        
          
          me-8
        
      
      
        Right-to-left
        
          
          ms-8
        
        
          
          me-8
        
      
    
  }

```html
<!-- [!code classes:ms-8,me-8] -->
<!-- [!code word:dir="ltr"] -->
<!-- [!code word:dir="rtl"] -->
<div>
  <div dir="ltr">
    <div class="ms-8 ...">ms-8</div>
    <div class="me-8 ...">me-8</div>
  </div>
  <div dir="rtl">
    <div class="ms-8 ...">ms-8</div>
    <div class="me-8 ...">me-8</div>
  </div>
</div>
```

Use the `mbs-` and `mbe-` utilities to set the `margin-block-start` and `margin-block-end` logical properties, which map to either the top or bottom side based on the writing mode:

```html
<!-- [!code classes:mbs-8] -->
<div class="mbs-8 ...">mbs-8</div>
```

### Adding space between children

Use `space-x-` or `space-y-` utilities like `space-x-4` and `space-y-8` to control the space between elements:

  {
    
      
        
          
        
        01
        02
        03
      
    
  }

```html
<!-- [!code classes:space-x-4] -->
<div class="flex space-x-4 ...">
  <div>01</div>
  <div>02</div>
  <div>03</div>
</div>
```

#### Reversing children order

If your elements are in reverse order (using say `flex-row-reverse` or `flex-col-reverse`), use the `space-x-reverse` or `space-y-reverse` utilities to ensure the space is added to the correct side of each element:

  {
    
      
        
          
        
        01
        02
        03
      
    
  }

```html
<!-- [!code classes:flex-row-reverse,space-x-4,space-x-reverse] -->
<div class="flex flex-row-reverse space-x-4 space-x-reverse ...">
  <div>01</div>
  <div>02</div>
  <div>03</div>
</div>
```

#### Limitations

The space utilities are really just a shortcut for adding margin to all-but-the-last-item in a group, and aren't designed to handle complex cases like grids, layouts that wrap, or situations where the children are rendered in a complex custom order rather than their natural DOM order.

For those situations, it's better to use the [gap utilities](/docs/gap) when possible, or add margin to every element with a matching negative margin on the parent.

Additionally, the space utilities are not designed to work together with the [divide utilities](/docs/border-width#between-children). For those situations, consider adding margin/padding utilities to the children instead.

### Using a custom value

### Responsive design

## Customizing your theme
