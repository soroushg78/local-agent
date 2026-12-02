## Time\Duration::sub

Subtracts a duration

```php
public Time\DurationTime\Duration::sub Time\Durationduration
```

Returns the difference between this duration and duration. The signs of both durations are taken into account, so subtracting a negative duration lengthens a positive one. If duration is longer than this duration, the result is negative.

- **duration**: The duration to subtract.

Returns a new Time\Duration object.

### Time\Duration::sub example

```php
<?php
var_dump(\Time\Duration::fromSeconds(10)->sub(\Time\Duration::fromMilliseconds(2500)));

// Subtracting a larger duration results in a negative duration.
var_dump(\Time\Duration::fromSeconds(1)->sub(\Time\Duration::fromSeconds(3)));

   
```
