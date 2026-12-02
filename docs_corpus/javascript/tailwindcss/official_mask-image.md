# mask-image

Utilities for controlling an element

<path
      fill="url(#checkerboard)"
      stroke="#000"
      strokeOpacity=".05"
      d="M5 .5h22A3.5 3.5 0 0 1 30.5 4v19.6a3.5 3.5 0 0 1-1.853 3.088L16 33.433 3.353 26.688A3.5 3.5 0 0 1 1.5 23.6V4A3.5 3.5 0 0 1 5 .5Z"
    />
    <path
      fill="currentColor"
      d="M1 4a4 4 0 0 1 4-4h22a4 4 0 0 1 4 4v19.6a4 4 0 0 1-2.118 3.53L16 34 3.118 27.13A4 4 0 0 1 1 23.6V4Z"
    />
  

| Utility Class | CSS Properties |
|:---|:---|
| `mask-[]` | `mask-image: ;` |
| `mask-(<custom-property>)` | `mask-image: var(<custom-property>);` |
| `mask-none` | `mask-image: none;` |
| `mask-t-from-[]` | `mask-image: linear-gradient(to top, black , transparent var(--tw-mask-top-to));` |
| `mask-t-to-[]` | `mask-image: linear-gradient(to top, black var(--tw-mask-top-from), transparent );` |
| `mask-radial-[]` | `mask-image: radial-gradient();` |
| `mask-radial-[]` | `--tw-mask-radial-size: ;` |
| `mask-radial-[_]` | `--tw-mask-radial-size:  ;` |
| `mask-circle` | `--tw-mask-radial-shape: circle;` |
| `mask-ellipse` | `--tw-mask-radial-shape: ellipse;` |
| `mask-radial-closest-corner` | `--tw-mask-radial-size: closest-corner;` |
| `mask-radial-closest-side` | `--tw-mask-radial-size: closest-side;` |
| `mask-radial-farthest-corner` | `--tw-mask-radial-size: farthest-corner;` |
| `mask-radial-farthest-side` | `--tw-mask-radial-size: farthest-side;` |
| `mask-radial-at-top-left` | `--tw-mask-radial-position: top left;` |
| `mask-radial-at-top` | `--tw-mask-radial-position: top;` |
| `mask-radial-at-top-right` | `--tw-mask-radial-position: top right;` |
| `mask-radial-at-left` | `--tw-mask-radial-position: left;` |
| `mask-radial-at-center` | `--tw-mask-radial-position: center;` |
| `mask-radial-at-right` | `--tw-mask-radial-position: right;` |
| `mask-radial-at-bottom-left` | `--tw-mask-radial-position: bottom left;` |
| `mask-radial-at-bottom` | `--tw-mask-radial-position: bottom;` |
| `mask-radial-at-bottom-right` | `--tw-mask-radial-position: bottom right;` |

## Examples

### Using an image mask

Use the `mask-[]` syntax to set the mask image of an element:

  {
    <Stripes
      border
      className="relative mx-auto flex h-48 w-full max-w-96 items-center justify-center overflow-hidden rounded-lg sm:w-96"
    >
      <div
        className="h-full w-full bg-[url(https://images.unsplash.com/photo-1554629947-334ff61d85dc?ixid=MnwxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8&ixlib=rb-1.2.1&auto=format&fit=crop&w=1000&h=1000&q=80)] bg-cover bg-center bg-no-repeat mask-size-[110%_90%] mask-center mask-no-repeat"
        style={{ maskImage: `url(${maskImg.src})` }}
      >
    
  }

```html
<!-- [!code classes:mask-[url(/img/scribble.png)]] -->
<div class="mask-[url(/img/scribble.png)] bg-[url(/img/mountains.jpg)] ...">
  <!-- ... -->
</div>
```

### Masking edges

Use utilities like `mask-b-from-` and `mask-t-to-` to add a linear gradient mask to a single side of an element:

  {
    
      
        mask-t-from-50%
        
          
          
        
      
      
        mask-r-from-30%
        
          
          
        
      
      
        mask-l-from-50% mask-l-to-90%
        
          
          
        
      
      
        mask-b-from-20% mask-b-to-80%
        
          
          
        
      
    
  }

```html
<!-- [!code classes:mask-t-from-50%,mask-r-from-30%,mask-l-from-50%,mask-l-to-90%,mask-b-from-20%,mask-b-to-80%] -->
<div class="mask-t-from-50% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-r-from-30% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-l-from-50% mask-l-to-90% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-b-from-20% mask-b-to-80% bg-[url(/img/mountains.jpg)] ..."></div>
```

Additionally, use utilities like `mask-x-from-70%` and `mask-y-to-90%` to apply a mask to two sides of an element at the same time:

  {
    
      
        mask-x-from-70% mask-x-to-90%
        
          
          
        
      
      
        mask-y-from-70% mask-y-to-90%
        
          
          
        
      
    
  }

```html
<!-- [!code classes:mask-x-from-70%,mask-x-to-90%,mask-y-from-70%,mask-y-to-90%] -->
<div class="mask-x-from-70% mask-x-to-90% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-y-from-70% mask-y-to-90% bg-[url(/img/mountains.jpg)] ..."></div>
```

By default, linear gradient masks transition from black to transparent, but you can customize the gradient colors using the `mask--from-` and `mask--to-` utilities.

### Adding an angled linear mask

Use utilities like `mask-linear-`, `mask-linear-from-20`, and `mask-linear-to-40` to add a custom linear gradient mask to an element:

  {
    
      
        mask-linear-50
        
          
          
        
      
      
        -mask-linear-50
        
          
          
        
      
    
  }

```html
<!-- [!code classes:mask-linear-50,mask-linear-from-60%,mask-linear-to-80%,-mask-linear-50] -->
<div class="mask-linear-50 mask-linear-from-60% mask-linear-to-80% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="-mask-linear-50 mask-linear-from-60% mask-linear-to-80% bg-[url(/img/mountains.jpg)] ..."></div>
```

### Adding a radial mask

Use the `mask-radial-from-` and `mask-radial-to-` utilities to add a radial gradient mask to an element:

  {
    
      <img
        src={KeyboardLight.src}
        className="aspect-square max-h-72 w-full mask-radial-[100%_200%] mask-radial-from-transparent mask-radial-from-15% mask-radial-to-black mask-radial-to-60% mask-radial-at-right object-cover object-top-left dark:hidden"
        alt=""
      />
      <img
        src={KeyboardDark.src}
        className="hidden aspect-square max-h-72 w-full mask-radial-[100%_200%] mask-radial-from-transparent mask-radial-from-15% mask-radial-to-black mask-radial-to-60% mask-radial-at-right object-cover object-top-left dark:block"
        alt=""
      />
      
        Speed
        Built for power users
        
          Work faster than ever with our keyboard shortcuts
        
      
    
  }

```html
<!-- [!code classes:mask-radial-from-75%] -->
<div class="flex items-center gap-4">
  <img class="mask-radial-[100%_100%] mask-radial-from-75% mask-radial-at-left ..." src="/img/keyboard.png" />
  <div class="font-medium">
    <p class="font-mono text-xs text-blue-500 uppercase dark:text-blue-400">Speed</p>
    <p class="mt-2 text-base text-gray-700 dark:text-gray-300">Built for power users</p>
    <p class="mt-1 text-sm leading-relaxed text-balance text-gray-500">
      Work faster than ever with customizable keyboard shortcuts
    </p>
  </div>
</div>
```

By default, radial gradient masks transition from black to transparent, but you can customize the gradient colors using the `mask-radial-from-` and `mask-radial-to-` utilities.

#### Setting the radial position

Use utilities like `mask-radial-at-bottom-left` and `mask-radial-at-[35%_35%]` to set the position of the center of the radial gradient mask:

  {
    
      
        mask-radial-at-top-left
        
          
          
        
      
      
        mask-radial-at-top
        
          
          
        
      
      
        mask-radial-at-top-right
        
          
          
        
      
      
        mask-radial-at-left
        
          
          
        
      
      
        mask-radial-at-center
        
          
          
        
      
      
        mask-radial-at-right
        
          
          
        
      
      
        mask-radial-at-bottom-left
        
          
          
        
      
      
        mask-radial-at-bottom
        
          
          
        
      
      
        mask-radial-at-bottom-right
        
          
          
        
      
    
  }

```html
<!-- [!code classes:mask-radial-at-top-left,mask-radial-at-top,mask-radial-at-top-right,mask-radial-at-left,mask-radial-at-center,mask-radial-at-right,mask-radial-at-bottom,mask-radial-at-bottom-left,mask-radial-at-bottom-right] -->
<div class="mask-radial-at-top-left mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-at-top mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-at-top-right mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-at-left mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-at-center mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-at-right mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-at-bottom-left mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-at-bottom mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-at-bottom-right mask-radial-from-100% bg-[url(/img/mountains.jpg)] ..."></div>
```

This is different from [`mask-position`](/docs/mask-position) which sets the position of the mask image itself, not the radial gradient.

#### Setting the radial size

Use utilities like `mask-radial-closest-corner` and `mask-radial-farthest-side` to set the size of the radial gradient mask:

  {
    
      
        mask-radial-closest-side
        
          
          
        
      
      
        mask-radial-closest-corner
        
          
          
        
      
      
        mask-radial-farthest-side
        
          
          
        
      
      
        mask-radial-farthest-corner
        
          
          
        
      
    
  }

```html
<!-- [!code classes:mask-radial-farthest-corner,mask-radial-farthest-side,mask-radial-closest-corner,mask-radial-closest-side] -->
<div class="mask-radial-closest-side mask-radial-from-100% mask-radial-at-[30%_30%] bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-closest-corner mask-radial-from-100% mask-radial-at-[30%_30%] bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-farthest-side mask-radial-from-100% mask-radial-at-[30%_30%] bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-radial-farthest-corner mask-radial-from-100% mask-radial-at-[30%_30%] bg-[url(/img/mountains.jpg)] ..."></div>
```

When setting a custom radial gradient size, the units you can use depend on the `<ending-shape>` of the gradient which is set to `ellipse` by default.

With `mask-circle`, you can only use a single fixed length, like `mask-radial-[5rem]`. Whereas with `mask-ellipse`, you can specify each axis as a fixed length or percentage, like `mask-radial-[40%_80%]`.

### Adding a conic mask

Use the `mask-conic-from-`, `mask-conic-to-` and `mask-conic-` utilities to add a conic gradient mask to an element:

  {
    
      
        
        
      
      
        Storage used: 75%
        
          0.48 GB out of 2 GB remaining
        
      
    
  }

```html
<!-- [!code classes:mask-conic-from-75%,mask-conic-to-75%] -->
<div class="flex items-center gap-5 rounded-xl bg-white p-4 shadow-lg ring-1 ring-black/5 dark:bg-gray-800">
  <div class="grid grid-cols-1 grid-rows-1">
    <div class="border-4 border-gray-100 dark:border-gray-700 ..."></div>
    <div class="border-4 border-amber-500 mask-conic-from-75% mask-conic-to-75% dark:border-amber-400 ..."></div>
  </div>
  <div class="w-0 flex-1 text-sm text-gray-950 dark:text-white">
    <p class="font-medium">Storage used: 75%</p>
    <p class="mt-1 text-gray-500 dark:text-gray-400"><span class="font-medium">0.48 GB</span> out of 2 GB remaining</p>
  </div>
</div>
```

By default, conic gradient masks transition from black to transparent, but you can customize the gradient colors using the `mask-conic-from-` and `mask-conic-to-` utilities.

### Combining masks

Gradient mask utilities, like `mask-radial-from-`, `mask-conic-to-`, and `mask-l-from-` can be combined to create more complex gradient masks:

  {
    
      
        
          
          
        
      
      
        
          
          
        
      
    
  }

```html
<!-- [!code classes:mask-b-from-50%,mask-radial-[50%_90%],mask-radial-from-80%,mask-r-from-80%,mask-b-from-80%,mask-radial-from-70%,mask-radial-to-85%] -->
<div class="mask-b-from-50% mask-radial-[50%_90%] mask-radial-from-80% bg-[url(/img/mountains.jpg)] ..."></div>
<div class="mask-r-from-80% mask-b-from-80% mask-radial-from-70% mask-radial-to-85% bg-[url(/img/mountains.jpg)] ..."></div>
```

This behavior relies on the fact that Tailwind sets the [`mask-composite` property](/docs/mask-composite) to `intersect` by default. Changing this property will affect how the gradient masks are combined.

### Removing mask images

Use the `mask-none` utility to remove an existing mask image from an element:

```html
<!-- [!code classes:mask-none] -->
<div class="mask-none">
  <!-- ... -->
</div>
```

### Using a custom value

<UsingACustomValue
  utilities={["mask-linear", "mask-radial"]}
  name="mask image"
  value="70deg,transparent_10%,black,transparent_80%"
  variable="mask"
/>

### Responsive design

## Customizing your theme
