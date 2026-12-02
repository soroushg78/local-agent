# transition-property

Utilities for controlling which CSS properties transition.

| Utility Class | CSS Properties |
|:---|:---|
| `transition-none` | `transition-property: none;` |

## Examples

### Basic example

Use utilities like `transition` and `transition-colors` to specify which properties should transition when they change:

  {
    
      
        Save Changes
      
    
  }

```html
<!-- [!code classes:transition] -->
<button class="bg-blue-500 transition delay-150 duration-300 ease-in-out hover:-translate-y-1 hover:scale-110 hover:bg-indigo-500 ...">
  Save Changes
</button>
```

### Supporting reduced motion

For situations where the user has specified that they prefer reduced motion, you can conditionally apply animations and transitions using the `motion-safe` and `motion-reduce` variants:

```html
<!-- [!code classes:motion-reduce:transition-none,motion-reduce:hover:transform-none] -->
<!-- prettier-ignore -->
<button class="transform transition hover:-translate-y-1 motion-reduce:transition-none motion-reduce:hover:transform-none ...">
  <!-- ... -->
</button>
```

### Using a custom value

<UsingACustomValue
  element="button"
  utility="transition"
  value="height"
  name="transition properties"
  variable="properties"
/>

### Responsive design

<ResponsiveDesign
  element="button"
  property="transition-property"
  defaultClass="transition-none"
  featuredClass="transition-all"
/>
