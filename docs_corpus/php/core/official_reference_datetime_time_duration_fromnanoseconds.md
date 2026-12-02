## Time\Duration::fromNanoseconds

Creates a duration from a number of nanoseconds

```php
public static Time\DurationTime\Duration::fromNanoseconds intnanoseconds
```

Creates a non-negative duration of nanoseconds nanoseconds. The value is normalized into whole seconds and nanoseconds, see the Time\Duration::$seconds and Time\Duration::$nanoseconds properties.

- **nanoseconds**: The number of nanoseconds. Must be greater than or equal to 0.

Returns a new Time\Duration object.

If nanoseconds is negative, a ValueError is thrown.

### Time\Duration::fromNanoseconds example

```php
<?php
var_dump(\Time\Duration::fromNanoseconds(1_500_000_000));

   
```

### Measuring elapsed time with hrtime

```php
<?php
$start = hrtime(true);
usleep(1000);
$elapsed = \Time\Duration::fromNanoseconds(hrtime(true) - $start);

var_dump($elapsed);

   
```
