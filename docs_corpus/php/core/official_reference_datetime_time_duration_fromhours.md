## Time\Duration::fromHours

Creates a duration from a number of hours

```php
public static Time\DurationTime\Duration::fromHours inthours
```

Creates a non-negative duration of hours hours. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::$seconds and Time\Duration::$nanoseconds properties.

- **hours**: The number of hours. Must be greater than or equal to 0.

Returns a new Time\Duration object.

If hours is negative, a ValueError is thrown.

### Time\Duration::fromHours example

```php
<?php
var_dump(\Time\Duration::fromHours(24));

try {
    \Time\Duration::fromHours(PHP_INT_MAX);
} catch (\Time\TimeException $e) {
    echo $e->getMessage(), PHP_EOL;
}

   
```
