# top / right / bottom / left

Utilities for controlling the placement of positioned elements.

| Utility Class | CSS Properties |
|:---|:---|
| `` | `calc(var(--spacing) * )` |
| `` | `calc( * 100%)` |
| `px` | `1px` |
| `full` | `100%` |
| `auto` | `auto` |
| `(<custom-property>)` | `var(<custom-property>)` |
| `[]` | `` |
| `inset` | `top` |

### Responsive design

<ResponsiveDesign
  properties={[
    "inset",
    "inset-x",
    "inset-y",
    "inset-s",
    "inset-e",
    "inset-bs",
    "inset-be",
    "top",
    "left",
    "bottom",
    "right",
  ]}
  defaultClass="top-4"
  featuredClass="top-6"
/>

## Customizing your theme

<CustomizingYourSpacingScale
  utilities={[
    "inset",
    "inset-x",
    "inset-y",
    "inset-s",
    "inset-e",
    "inset-bs",
    "inset-be",
    "top",
    "left",
    "bottom",
    "right",
  ]}
/>
