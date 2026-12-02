# text-underline-offset

Utilities for controlling the offset of a text underline.

| Utility Class | CSS Properties |
|:---|:---|
| `underline-offset-` | `text-underline-offset: px;` |
| `-underline-offset-` | `text-underline-offset: calc(px * -1);` |
| `underline-offset-auto` | `text-underline-offset: auto;` |
| `underline-offset-(<custom-property>)` | `text-underline-offset: var(<custom-property>);` |
| `underline-offset-[]` | `text-underline-offset: ;` |

## Examples

### Basic example

Use `underline-offset-` utilities like `underline-offset-2` and `underline-offset-4` to change the offset of a text underline:

  {
    
      
        underline-offset-1
        The quick brown fox jumps over the lazy dog.
      
      
        underline-offset-2
        The quick brown fox jumps over the lazy dog.
      
      
        underline-offset-4
        The quick brown fox jumps over the lazy dog.
      
      
        underline-offset-8
        The quick brown fox jumps over the lazy dog.
      
    
  }

```html
<!-- [!code classes:underline-offset-1] -->
<p class="underline underline-offset-1">The quick brown fox...</p>
<!-- [!code classes:underline-offset-2] -->
<p class="underline underline-offset-2">The quick brown fox...</p>
<!-- [!code classes:underline-offset-4] -->
<p class="underline underline-offset-4">The quick brown fox...</p>
<!-- [!code classes:underline-offset-8] -->
<p class="underline underline-offset-8">The quick brown fox...</p>
```

### Using a custom value

### Responsive design

<ResponsiveDesign
  element="p"
  property="text-underline-offset"
  defaultClass="underline"
  featuredClass="underline-offset-4"
/>
