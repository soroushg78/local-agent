# list-style-image

Utilities for controlling the marker images for list items.

| Utility Class | CSS Properties |
|:---|:---|
| `list-image-[]` | `list-style-image: ;` |
| `list-image-(<custom-property>)` | `list-style-image: var(<custom-property>);` |
| `list-image-none` | `list-style-image: none;` |

## Examples

### Basic example

Use the `list-image-[]` syntax to control the marker image for list items:

  {
    
      
        
          5 cups chopped Porcini mushrooms
          1/2 cup of olive oil
          3lb of celery
        
      
    
  }

```html
<!-- [!code classes:list-image-[url(/img/checkmark.png)]] -->
<ul class="list-image-[url(/img/checkmark.png)]">
  <li>5 cups chopped Porcini mushrooms</li>
  <!-- ... -->
</ul>
```

### Using a CSS variable

Use the list-image-{'(<custom-property>)'} syntax to control the marker image for list items using a CSS variable:

```html
<!-- [!code classes:list-image-(--my-list-image)] -->
<ul class="list-image-(--my-list-image)">
  <!-- ... -->
</ul>
```

This is just a shorthand for list-image-{'[var(<custom-property>)]'} that adds the `var()` function for you automatically.

### Removing a marker image

Use the `list-image-none` utility to remove an existing marker image from list items:

```html
<!-- [!code classes:list-image-none] -->
<ul class="list-image-none">
  <!-- ... -->
</ul>
```

### Responsive design

<ResponsiveDesign
  property="list-style-image"
  defaultClass="list-image-none"
  featuredClass="list-image-[url(/img/checkmark.png)]"
  element="ul"
/>
