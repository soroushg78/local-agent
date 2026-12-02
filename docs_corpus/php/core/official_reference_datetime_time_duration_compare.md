## Time\Duration::compare

Compares two durations

```php
public static intTime\Duration::compare Time\Durationa Time\Durationb
```

Compares the durations a and b, taking their signs into account. The return value is suitable as the result of a callback for usort.

The same ordering is used by the comparison operators when both operands are Time\Duration objects.

- **a**: The first duration.

- **b**: The second duration.

Returns a value less than 0 if a is shorter than b, a value greater than 0 if a is longer than b, and 0 if both durations are equal. No particular meaning can be reliably inferred from the value aside from its sign. Negative durations are always smaller than positive ones.

### Time\Duration::compare example

```php
<?php
$oneSecond = \Time\Duration::fromSeconds(1);
$oneAndAHalfSeconds = \Time\Duration::fromMilliseconds(1500);
$billionNanoseconds = \Time\Duration::fromNanoseconds(1_000_000_000);

var_dump(\Time\Duration::compare($oneSecond, $oneAndAHalfSeconds) < 0);
var_dump(\Time\Duration::compare($oneAndAHalfSeconds, $oneSecond) > 0);
var_dump(\Time\Duration::compare($oneSecond, $billionNanoseconds) === 0);

// Negative durations are smaller than positive ones.
var_dump(\Time\Duration::compare($oneSecond->negate(), $oneSecond) < 0);

   
```

### Sorting durations with Time\Duration::compare

```php
<?php
$durations = [
    \Time\Duration::fromMinutes(2),
    \Time\Duration::fromMilliseconds(250),
    \Time\Duration::fromSeconds(5),
];

usort($durations, \Time\Duration::compare(...));

foreach ($durations as $duration) {
    printf("%d.%09d\n", $duration->seconds, $duration->nanoseconds);
}

   
```
