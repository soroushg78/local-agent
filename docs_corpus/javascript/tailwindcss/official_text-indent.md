# text-indent

Utilities for controlling the amount of empty space shown before text in a block.

| Utility Class | CSS Properties |
|:---|:---|
| `indent-` | `text-indent: calc(var(--spacing) * );` |
| `-indent-` | `text-indent: calc(var(--spacing) * -);` |
| `indent-px` | `text-indent: 1px;` |
| `-indent-px` | `text-indent: -1px;` |
| `indent-(<custom-property>)` | `text-indent: var(<custom-property>);` |
| `indent-[]` | `text-indent: ;` |

## Examples

### Basic example

Use `indent-` utilities like `indent-2` and `indent-8` to set the amount of empty space (indentation) that's shown before text in a block:

  {
    
      So I started to walk into the water. I won't lie to you boys, I was terrified. But I pressed on, and as I made my
      way past the breakers a strange calm came over me. I don't know if it was divine intervention or the kinship of
      all living things but I tell you Jerry at that moment, I was a marine biologist.
    
  }

```html
<!-- [!code classes:indent-8] -->
<p class="indent-8">So I started to walk into the water...</p>
```

### Using negative values

To use a negative text indent value, prefix the class name with a dash to convert it to a negative value:

  {
    
      So I started to walk into the water. I won't lie to you boys, I was terrified. But I pressed on, and as I made my
      way past the breakers a strange calm came over me. I don't know if it was divine intervention or the kinship of
      all living things but I tell you Jerry at that moment, I was a marine biologist.
    
  }

```html
<!-- [!code classes:-indent-8] -->
<p class="-indent-8">So I started to walk into the water...</p>
```

### Using a custom value

### Responsive design
