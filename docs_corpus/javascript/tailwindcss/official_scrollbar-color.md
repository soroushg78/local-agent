# scrollbar-color

Utilities for controlling the color of an element

## Examples

### Setting the scrollbar color

Use utilities like `scrollbar-thumb-sky-700` and `scrollbar-track-sky-100` to control the colors of a scrollbar:

  {
    
      
        
          The Cerulean Archives occupy three narrow floors above the old observatory, each lined with drawers of star
          maps, expedition notes, and brass instruments cataloged by hand.
        
        
          On winter mornings, the staff rolls ladders between the shelves while pale light cuts through the roof windows
          and settles on the reading tables.
        
        
          Visitors can request anything from the collection, but most come for the atlases that chart coastlines no
          longer found on modern maps.
        
        
          Every returned volume is inspected, dusted, and wrapped before being carried back into the stacks for the next
          researcher.
        
      
    
  }

```html
<!-- [!code classes:scrollbar-thumb-sky-700,scrollbar-track-sky-100] -->
<div class="scrollbar-thumb-sky-700 scrollbar-track-sky-100 overflow-auto ...">
  <!-- ... -->
</div>
```

You can set the thumb and track colors independently. If you set one without the other, the unset color defaults to transparent.

### Changing the opacity

Use the color opacity modifier to control the opacity of an element's scrollbar colors:

  {
    
      
        
          The Cerulean Archives occupy three narrow floors above the old observatory, each lined with drawers of star
          maps, expedition notes, and brass instruments cataloged by hand.
        
        
          On winter mornings, the staff rolls ladders between the shelves while pale light cuts through the roof windows
          and settles on the reading tables.
        
        
          Visitors can request anything from the collection, but most come for the atlases that chart coastlines no
          longer found on modern maps.
        
        
          Every returned volume is inspected, dusted, and wrapped before being carried back into the stacks for the next
          researcher.
        
      
    
  }

```html
<!-- [!code word:/60] -->
<!-- [!code word:/10] -->
<div class="scrollbar-thumb-slate-900/60 scrollbar-track-slate-900/10 ...">
  <!-- ... -->
</div>
```

### Using a custom value

Use utilities like `scrollbar-thumb-[]` and `scrollbar-track-[]` to set scrollbar colors based on
completely custom values:

```html
<!-- [!code classes:scrollbar-thumb-[#0f766e],scrollbar-track-[#ccfbf1]] -->
<div class="scrollbar-thumb-[#0f766e] scrollbar-track-[#ccfbf1] ...">
  <!-- ... -->
</div>
```

For CSS variables, you can also use the `scrollbar-thumb-(<custom-property>)` and
`scrollbar-track-(<custom-property>)` syntax:

```html
<!-- [!code classes:scrollbar-thumb-(--my-scrollbar-thumb),scrollbar-track-(--my-scrollbar-track)] -->
<div class="scrollbar-thumb-(--my-scrollbar-thumb) scrollbar-track-(--my-scrollbar-track) ...">
  <!-- ... -->
</div>
```

### Applying on hover

```html
<!-- [!code classes:hover:scrollbar-thumb-sky-500] -->
<div class="scrollbar-thumb-sky-700 hover:scrollbar-thumb-sky-500 ...">
  <!-- ... -->
</div>
```

### Responsive design

<ResponsiveDesign
  property="scrollbar-color"
  defaultClass="scrollbar-thumb-slate-900 scrollbar-track-slate-200"
  featuredClass="scrollbar-thumb-sky-700"
/>

## Customizing your theme
