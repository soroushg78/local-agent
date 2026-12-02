## Time\Duration::fromMicroseconds

Creates a duration from a number of microseconds

```php
public static Time\DurationTime\Duration::fromMicroseconds intmicroseconds
```

Creates a non-negative duration of microseconds microseconds. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::$seconds and Time\Duration::$nanoseconds properties.

- **microseconds**: The number of microseconds. Must be greater than or equal to 0.

Returns a new Time\Duration object.

If microseconds is negative, a ValueError is thrown.

### Time\Duration::fromMicroseconds example

```php
<?php
var_dump(\Time\Duration::fromMicroseconds(1_500_000));

   
```
