# appearance

Utilities for suppressing native form control styling.

| Utility Class | CSS Properties |
|:---|:---|
| `appearance-none` | `appearance: none;` |
| `appearance-auto` | `appearance: auto;` |

## Examples

### Removing default appearance

Use `appearance-none` to reset any browser specific styling on an element:

  {
    
      
        
          Yes
          No
          Maybe
        
        
          Default browser styles applied
        
      
      
        
          <svg
            className="pointer-events-none relative right-1 z-10 col-start-1 row-start-1 h-4 w-4 self-center justify-self-end forced-colors:hidden"
            viewBox="0 0 16 16"
            fill="currentColor"
            aria-hidden="true"
          >
            <path
              fillRule="evenodd"
              d="M4.22 6.22a.75.75 0 0 1 1.06 0L8 8.94l2.72-2.72a.75.75 0 1 1 1.06 1.06l-3.25 3.25a.75.75 0 0 1-1.06 0L4.22 7.28a.75.75 0 0 1 0-1.06Z"
              clipRule="evenodd"
            />
          
          
            Yes
            No
            Maybe
          
        
        Remove default browser styles
      
    
  }

```html
<!-- [!code classes:appearance-none] -->
<select>
  <option>Yes</option>
  <option>No</option>
  <option>Maybe</option>
</select>

<div class="grid">
  <select class="col-start-1 row-start-1 appearance-none bg-gray-50 dark:bg-gray-800 ...">
    <option>Yes</option>
    <option>No</option>
    <option>Maybe</option>
  </select>
  <svg class="pointer-events-none col-start-1 row-start-1 ...">
    <!-- ... -->
  </svg>
</div>
```

This utility is often used when creating custom form components.

### Restoring default appearance

Use `appearance-auto` to restore the default browser specific styling on an element:

  {
    
      
        <label
          htmlFor="checkbox_2"
          className="mx-6 grid grid-flow-col items-center gap-3 text-sm font-semibold text-gray-900 select-none dark:text-gray-200"
        >
          
            <input
              type="checkbox"
              id="checkbox_2"
              defaultChecked
              className="peer col-start-1 row-start-1 h-4 w-4 appearance-none rounded border border-gray-300 ring-transparent checked:border-violet-600 checked:bg-violet-600 dark:border-gray-600 dark:checked:border-violet-600 forced-colors:appearance-auto"
            />
            <svg
              viewBox="0 0 14 14"
              fill="none"
              className="invisible col-start-1 row-start-1 stroke-white peer-checked:visible dark:text-violet-300 forced-colors:hidden"
            >
              
            
          
          Falls back to default appearance
        
      
      
        <label
          htmlFor="checkbox_1"
          className="mx-6 grid grid-flow-col items-center gap-3 text-sm font-semibold text-gray-900 select-none dark:text-gray-200"
        >
          
            <input
              type="checkbox"
              id="checkbox_1"
              defaultChecked
              className="peer col-start-1 row-start-1 h-4 w-4 appearance-none rounded border border-gray-300 ring-transparent checked:border-violet-600 checked:bg-violet-600 dark:border-gray-600 dark:checked:border-violet-600"
            />
            <svg
              viewBox="0 0 14 14"
              fill="none"
              className="invisible col-start-1 row-start-1 stroke-white peer-checked:visible dark:text-violet-300"
            >
              
            
          
          Keeps custom appearance
        
      
    
  }

```html
<!-- [!code classes:forced-colors:appearance-auto,forced-colors:hidden] -->
<label>
  <div>
    <input type="checkbox" class="appearance-none forced-colors:appearance-auto ..." />
    <svg class="invisible peer-checked:visible forced-colors:hidden ...">
      <!-- ... -->
    </svg>
  </div>
  Falls back to default appearance
</label>

<label>
  <div>
    <input type="checkbox" class="appearance-none ..." />
    <svg class="invisible peer-checked:visible ...">
      <!-- ... -->
    </svg>
  </div>
  Keeps custom appearance
</label>
```

This is useful for reverting to the standard browser controls in certain accessibility modes.

### Responsive design

<ResponsiveDesign
  element="select"
  property="appearance"
  defaultClass="appearance-auto"
  featuredClass="appearance-none"
/>
