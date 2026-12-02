# text-decoration-style

Utilities for controlling the style of text decorations.

| Utility Class | CSS Properties |
|:---|:---|
| `decoration-solid` | `text-decoration-style: solid;` |
| `decoration-double` | `text-decoration-style: double;` |
| `decoration-dotted` | `text-decoration-style: dotted;` |
| `decoration-dashed` | `text-decoration-style: dashed;` |
| `decoration-wavy` | `text-decoration-style: wavy;` |

## Examples

### Basic example

Use utilities like `decoration-dotted` and `decoration-dashed` to change the [text decoration](/docs/text-decoration-line) style of an element:

  {
    
      
        decoration-solid
        The quick brown fox jumps over the lazy dog.
      
      
        decoration-double
        <p
          className="text-lg font-medium underline decoration-double"
          children="The quick brown fox jumps over the lazy dog."
        />
      
      
        decoration-dotted
        The quick brown fox jumps over the lazy dog.
      
      
        decoration-dashed
        The quick brown fox jumps over the lazy dog.
      
      
        decoration-wavy
        The quick brown fox jumps over the lazy dog.
      
    
  }

```html
<!-- [!code classes:decoration-solid,decoration-double,decoration-dotted,decoration-dashed,decoration-wavy] -->
<p class="underline decoration-solid">The quick brown fox...</p>
<p class="underline decoration-double">The quick brown fox...</p>
<p class="underline decoration-dotted">The quick brown fox...</p>
<p class="underline decoration-dashed">The quick brown fox...</p>
<p class="underline decoration-wavy">The quick brown fox...</p>
```

### Responsive design

<ResponsiveDesign
  element="p"
  property="text-decoration-style"
  defaultClass="underline"
  featuredClass="decoration-dashed"
/>
