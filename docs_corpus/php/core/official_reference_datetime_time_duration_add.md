## Time\Duration::add

Adds a duration

```php
public Time\DurationTime\Duration::add Time\Durationduration
```

Returns the sum of this duration and duration. The signs of both durations are taken into account, so adding a negative duration shortens a positive one.

- **duration**: The duration to add.

Returns a new Time\Duration object.

### Time\Duration::add example

```php
<?php
$total = \Time\Duration::fromMinutes(1)
    ->add(\Time\Duration::fromSeconds(30))
    ->add(\Time\Duration::fromMilliseconds(500));

var_dump($total);

// Adding a negative duration subtracts it.
$result = \Time\Duration::fromSeconds(10)
    ->add(\Time\Duration::fromSeconds(4)->negate());

var_dump($result->seconds);

   
```
