# line-height

Utilities for controlling the leading, or line height, of an element.

| Utility Class | CSS Properties |
|:---|:---|
| `text-/` | `font-size: ;\nline-height: calc(var(--spacing) * );` |
| `text-/(<custom-property>)` | `font-size: ;\nline-height: var(<custom-property>);` |
| `text-/[]` | `font-size: ;\nline-height: ;` |
| `leading-none` | `line-height: 1;` |
| `leading-` | `line-height: calc(var(--spacing) * );` |
| `leading-(<custom-property>)` | `line-height: var(<custom-property>);` |
| `leading-[]` | `line-height: ;` |

## Examples

### Basic example

Use font size utilities like `text-sm/6` and `text-lg/7` to set the font size and line-height of an element at the same time:

{
  
    
      text-sm/6
      
        So I started to walk into the water. I won't lie to you boys, I was terrified. But I pressed on, and as I made
        my way past the breakers a strange calm came over me. I don't know if it was divine intervention or the kinship
        of all living things but I tell you Jerry at that moment, I was a marine biologist.
      
    
    
      text-sm/7
      
        So I started to walk into the water. I won't lie to you boys, I was terrified. But I pressed on, and as I made
        my way past the breakers a strange calm came over me. I don't know if it was divine intervention or the kinship
        of all living things but I tell you Jerry at that moment, I was a marine biologist.
      
    
    
      text-sm/8
      
        So I started to walk into the water. I won't lie to you boys, I was terrified. But I pressed on, and as I made
        my way past the breakers a strange calm came over me. I don't know if it was divine intervention or the kinship
        of all living things but I tell you Jerry at that moment, I was a marine biologist.
      
    

  
}

```html
<!-- [!code classes:text-base/6,text-base/7,text-base/8] -->
<p class="text-base/6 ...">So I started to walk into the water...</p>
<p class="text-base/7 ...">So I started to walk into the water...</p>
<p class="text-base/8 ...">So I started to walk into the water...</p>
```

Each font size utility also sets a default line height when one isn't provided. You can learn more about these values and how to customize them in the [font-size documentation](/docs/font-size).

### Setting independently

Use `leading-` utilities like `leading-6` and `leading-7` to set the line height of an element independent of the font-size:

  {
    
      
        leading-6
        
          So I started to walk into the water. I won't lie to you boys, I was terrified. But I pressed on, and as I made
          my way past the breakers a strange calm came over me. I don't know if it was divine intervention or the
          kinship of all living things but I tell you Jerry at that moment, I was a marine biologist.
        
      
      
        leading-7
        
          So I started to walk into the water. I won't lie to you boys, I was terrified. But I pressed on, and as I made
          my way past the breakers a strange calm came over me. I don't know if it was divine intervention or the
          kinship of all living things but I tell you Jerry at that moment, I was a marine biologist.
        
      
      
        leading-8
        
          So I started to walk into the water. I won't lie to you boys, I was terrified. But I pressed on, and as I made
          my way past the breakers a strange calm came over me. I don't know if it was divine intervention or the
          kinship of all living things but I tell you Jerry at that moment, I was a marine biologist.
        
      
    
  }

```html
<!-- [!code classes:leading-6,leading-7,leading-8] -->
<p class="text-sm leading-6">So I started to walk into the water...</p>
<p class="text-sm leading-7">So I started to walk into the water...</p>
<p class="text-sm leading-8">So I started to walk into the water...</p>
```

### Removing the leading

Use the `leading-none` utility to set the line height of an element equal to its font size:

  {
    
      The quick brown fox jumps over the lazy dog.
    
  }

```html
<!-- [!code classes:leading-none] -->
<p class="text-2xl leading-none ...">The quick brown fox...</p>
```

### Using a custom value

### Responsive design

## Customizing your theme
