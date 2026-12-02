# background-attachment

Utilities for controlling how a background image behaves when scrolling.

| Utility Class | CSS Properties |
|:---|:---|
| `bg-fixed` | `background-attachment: fixed;` |
| `bg-local` | `background-attachment: local;` |
| `bg-scroll` | `background-attachment: scroll;` |

## Examples

### Fixing the background image

Use the `bg-fixed` utility to fix the background image relative to the viewport:

  {
    
      
        
          
            My trip to the summit
          
          November 16, 2021 · 4 min read
          
            Maybe we can live without libraries, people like you and me. Maybe. Sure, we're too old to change the world,
            but what about that kid, sitting down, opening a book, right now, in a branch at the local library and
            finding drawings of pee-pees and wee-wees on the Cat in the Hat and the Five Chinese Brothers? Doesn't HE
            deserve better?
          
          
            Look. If you think this is about overdue fines and missing books, you'd better think again. This is about
            that kid's right to read a book without getting his mind warped! Or: maybe that turns you on, Seinfeld;
            maybe that's how y'get your kicks. You and your good-time buddies.
          
        
      
    
  }

```html
<!-- [!code classes:bg-fixed] -->
<div class="bg-[url(/img/mountains.jpg)] bg-fixed ...">
  <!-- ... -->
</div>
```

### Scrolling with the container

Use the `bg-local` utility to scroll the background image with the container and the viewport:

  {
    
      
        
          
            Because the mail never stops. It just keeps coming and coming and coming, there's never a let-up. It's
            relentless. Every day it piles up more and more and more. And you gotta get it out but the more you get it
            out the more it keeps coming in. And then the barcode reader breaks and it's Publisher's Clearing House day.
          
          &mdash; Newman
        
      
    
  }

```html
<!-- [!code classes:bg-local] -->
<div class="bg-[url(/img/mountains.jpg)] bg-local ...">
  <!-- ... -->
</div>
```

### Scrolling with the viewport

Use the `bg-scroll` utility to scroll the background image with the viewport, but not with the container:

  {
    
      
        
          
            Because the mail never stops. It just keeps coming and coming and coming, there's never a let-up. It's
            relentless. Every day it piles up more and more and more. And you gotta get it out but the more you get it
            out the more it keeps coming in. And then the barcode reader breaks and it's Publisher's Clearing House day.
          
          &mdash; Newman
        
      
    
  }

```html
<!-- [!code classes:bg-scroll] -->
<div class="bg-[url(/img/mountains.jpg)] bg-scroll ...">
  <!-- ... -->
</div>
```

### Responsive design
