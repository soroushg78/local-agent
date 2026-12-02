# align-items

Utilities for controlling how flex and grid items are positioned along a container

"Utilities for controlling how flex and grid items are positioned along a container's cross axis.";

| Utility Class | CSS Properties |
|:---|:---|
| `items-start` | `align-items: flex-start;` |
| `items-end` | `align-items: flex-end;` |
| `items-end-safe` | `align-items: safe flex-end;` |
| `items-center` | `align-items: center;` |
| `items-center-safe` | `align-items: safe center;` |
| `items-baseline` | `align-items: baseline;` |
| `items-baseline-last` | `align-items: last baseline;` |
| `items-stretch` | `align-items: stretch;` |

## Examples

### Stretch

Use the `items-stretch` utility to stretch items to fill the container's cross axis:

  {
    
      
      
        01
        02
        03
      
    
  }

```html
<!-- [!code classes:items-stretch] -->
<div class="flex items-stretch ...">
  <div class="py-4">01</div>
  <div class="py-12">02</div>
  <div class="py-8">03</div>
</div>
```

### Start

Use the `items-start` utility to align items to the start of the container's cross axis:

  {
    
      
      
        01
        02
        03
      
    
  }

```html
<!-- [!code classes:items-start] -->
<div class="flex items-start ...">
  <div class="py-4">01</div>
  <div class="py-12">02</div>
  <div class="py-8">03</div>
</div>
```

### Center

Use the `items-center` utility to align items along the center of the container's cross axis:

  {
    
      
      
        01
        02
        03
      
    
  }

```html
<!-- [!code classes:items-center] -->
<div class="flex items-center ...">
  <div class="py-4">01</div>
  <div class="py-12">02</div>
  <div class="py-8">03</div>
</div>
```

### End

Use the `items-end` utility to align items to the end of the container's cross axis:

  {
    
      
      
        01
        02
        03
      
    
  }

```html
<!-- [!code classes:items-end] -->
<div class="flex items-end ...">
  <div class="py-4">01</div>
  <div class="py-12">02</div>
  <div class="py-8">03</div>
</div>
```

### Baseline

Use the `items-baseline` utility to align items along the container's cross axis such that all of their baselines align:

  {
    
      
      
        01
        02
        03
      
    
  }

```html
<!-- [!code classes:items-baseline] -->
<div class="flex items-baseline ...">
  <div class="pt-2 pb-6">01</div>
  <div class="pt-8 pb-12">02</div>
  <div class="pt-12 pb-4">03</div>
</div>
```

### Last baseline

Use the `items-baseline-last` utility to align items along the container's cross axis such that all of their baselines align with the last baseline in the container:

  {
    
      
        
          
          Spencer Sharp
          Working on the future of astronaut recruitment at Space Recruit.
        
        <a
          href="#"
          className="font-mono text-xs font-medium text-gray-400 underline hover:text-blue-500 dark:text-gray-500"
        >
          spacerecruit.com
        
      
      
        
          <img
            className="size-8 rounded-full"
            src="https://images.unsplash.com/photo-1590895340509-793cb98788c9?q=80&w=256&h=256&&auto=format&fit=crop&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxwaG90by1wYWdlfHx8fGVufDB8fHx8fA%3D%3D"
            alt=""
          />
          Alex Reed
          A multidisciplinary designer.
        
        <a
          href="#"
          className="font-mono text-xs font-medium text-gray-400 underline hover:text-blue-500 dark:text-gray-500"
        >
          alex-reed.com
        
      
    
  }

```html
<!-- [!code classes:items-baseline-last] -->
<div class="grid grid-cols-[1fr_auto] items-baseline-last">
  <div>
    <img src="img/spencer-sharp.jpg" />
    <h4>Spencer Sharp</h4>
    <p>Working on the future of astronaut recruitment at Space Recruit.</p>
  </div>
  <p>spacerecruit.com</p>
</div>
```

This is useful for ensuring that text items align with each other, even if they have different heights.

### Responsive design
