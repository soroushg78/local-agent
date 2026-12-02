## Time\Duration::fromMilliseconds

Creates a duration from a number of milliseconds

```php
public static Time\DurationTime\Duration::fromMilliseconds intmilliseconds
```

Creates a non-negative duration of milliseconds milliseconds. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::$seconds and Time\Duration::$nanoseconds properties.

- **milliseconds**: The number of milliseconds. Must be greater than or equal to 0.

Returns a new Time\Duration object.

If milliseconds is negative, a ValueError is thrown.

### Time\Duration::fromMilliseconds example

```php
<?php
var_dump(\Time\Duration::fromMilliseconds(2500));

   
```
