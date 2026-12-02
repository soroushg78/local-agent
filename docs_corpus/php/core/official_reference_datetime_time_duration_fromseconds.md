## Time\Duration::fromSeconds

Creates a duration from a number of seconds and nanoseconds

```php
public static Time\DurationTime\Duration::fromSeconds intseconds intnanoseconds0
```

Creates a non-negative duration of seconds seconds plus nanoseconds nanoseconds.

- **seconds**: The number of whole seconds. Must be greater than or equal to 0.

- **nanoseconds**: The fraction of a second, in nanoseconds. Must be between 0 and 999999999, inclusive.

Returns a new Time\Duration object.

If seconds is negative, a ValueError is thrown.

If nanoseconds is negative, a ValueError is thrown.

If nanoseconds is greater than or equal to 1000000000, a ValueError is thrown.

### Time\Duration::fromSeconds example

```php
<?php
var_dump(\Time\Duration::fromSeconds(90));
var_dump(\Time\Duration::fromSeconds(1, 500_000_000));

try {
    \Time\Duration::fromSeconds(0, 1_000_000_000);
} catch (ValueError $e) {
    echo $e->getMessage(), PHP_EOL;
}

   
```
