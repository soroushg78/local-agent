# accent-color

Utilities for controlling the accented color of a form control.

CustomizingYourThemeColors,
  ResponsiveDesign,
  TargetingSpecificStates,
  UsingACustomValue,
} from "@/components/content.tsx";

| Utility Class | CSS Properties |
|:---|:---|
| `accent-inherit` | `accent-color: inherit;` |
| `accent-current` | `accent-color: currentColor;` |
| `accent-transparent` | `accent-color: transparent;` |
| `accent-(<custom-property>)` | `accent-color: var(<custom-property>);` |
| `accent-[]` | `accent-color: ;` |

## Examples

### Setting the accent color

Use utilities like `accent-rose-500` and `accent-lime-600` to change the accent color of an element:

  {
    
      
        
        Browser default
      
      
        
        Customized
      
    
  }

```html
<!-- [!code classes:accent-pink-500] -->
<label>
  <input type="checkbox" checked />
  Browser default
</label>
<label>
  <input class="accent-pink-500" type="checkbox" checked />
  Customized
</label>
```

This is helpful for styling elements like checkboxes and radio groups by overriding the browser's default color.

### Changing the opacity

Use the color opacity modifier to control the opacity of an element's accent color:

  {
    
      
        
        accent-purple-500/25
      
      
        
        accent-purple-500/75
      
    
  }

```html
<!-- [!code word:/25] -->
<!-- [!code word:/75] -->
<input class="accent-purple-500/25" type="checkbox" checked />
<input class="accent-purple-500/75" type="checkbox" checked />
```

Setting the accent color opacity has limited browser-support and only works in Firefox at this time.

### Using a custom value

<UsingACustomValue
  element="input"
  elementAttributes={{ type: "checkbox" }}
  utility="accent"
  value="#50d71e"
  name="accent color"
  variable="accent-color"
/>

### Applying on hover

  {
    
      
        
        Agree to terms
      
    
  }

```html
<!-- [!code classes:hover:accent-pink-500] -->
<input class="accent-black hover:accent-pink-500" type="checkbox" />
```

### Responsive design

<ResponsiveDesign
  element="input"
  elementAttributes={{ type: "checkbox" }}
  property="accent-color"
  defaultClass="accent-black"
  featuredClass="accent-pink-500"
/>

## Customizing your theme
