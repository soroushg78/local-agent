# text-decoration-thickness

Utilities for controlling the thickness of text decorations.

| Utility Class | CSS Properties |
|:---|:---|
| `decoration-` | `text-decoration-thickness: px;` |
| `decoration-from-font` | `text-decoration-thickness: from-font;` |
| `decoration-auto` | `text-decoration-thickness: auto;` |
| `decoration-(length:<custom-property>)` | `text-decoration-thickness: var(<custom-property>);` |
| `decoration-[]` | `text-decoration-thickness: ;` |

## Examples

### Basic example

Use `decoration-` utilities like `decoration-2` and `decoration-4` to change the [text decoration](/docs/text-decoration-line) thickness of an element:

  {
    
      
        decoration-1
        The quick brown fox jumps over the lazy dog.
      
      
        decoration-2
        The quick brown fox jumps over the lazy dog.
      
      
        decoration-4
        The quick brown fox jumps over the lazy dog.
      
    
  }

```html
<!-- [!code classes:decoration-1] -->
<p class="underline decoration-1">The quick brown fox...</p>
<!-- [!code classes:decoration-2] -->
<p class="underline decoration-2">The quick brown fox...</p>
<!-- [!code classes:decoration-4] -->
<p class="underline decoration-4">The quick brown fox...</p>
```

### Using a custom value

<UsingACustomValue
  element="p"
  utility="decoration"
  name="text decoration thickness"
  value="0.25rem"
  variable="decoration-thickness"
  dataType="length"
/>

### Responsive design

<ResponsiveDesign
  element="p"
  property="text-decoration-thickness"
  defaultClass="underline"
  featuredClass="decoration-4"
/>
