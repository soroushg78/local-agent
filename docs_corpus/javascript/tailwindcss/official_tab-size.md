# tab-size

Utilities for controlling the size of tab characters.

| Utility Class | CSS Properties |
|:---|:---|
| `tab-` | `tab-size: ;` |
| `tab-(<custom-property>)` | `tab-size: var(<custom-property>);` |
| `tab-[]` | `tab-size: ;` |

## Examples

### Basic example

Use `tab-` utilities like `tab-2` and `tab-8` to control the size of tab characters:

  
    
      tab-2

```jsx
function indent() {
	return 'tabbed';
}
```

    
    
      tab-8

```jsx
function indent() {
	return 'tabbed';
}
```

    

  

```html
<!-- [!code classes:tab-2,tab-8] -->
<pre class="tab-2 ...">function indent() {&#10;&#9;return 'tabbed'&#10;}</pre>
<pre class="tab-8 ...">function indent() {&#10;&#9;return 'tabbed'&#10;}</pre>
```

### Using a custom value

### Responsive design
