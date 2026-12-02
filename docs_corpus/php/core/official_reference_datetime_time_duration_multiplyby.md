## Time\Duration::multiplyBy

Multiplies the duration by an integer factor

```php
public Time\DurationTime\Duration::multiplyBy intfactor
```

Returns a duration that is factor times as long as this duration. The sign of the duration is preserved.

- **factor**: The factor to multiply by. Must be greater than or equal to 0; a factor of 0 results in a duration of zero.

Returns a new Time\Duration object.

If factor is negative, a ValueError is thrown.

### Time\Duration::multiplyBy example

```php
<?php
var_dump(\Time\Duration::fromMilliseconds(1500)->multiplyBy(4));

try {
    \Time\Duration::fromHours(1)->multiplyBy(3_000_000);
} catch (\Time\TimeException $e) {
    echo $e->getMessage(), PHP_EOL;
}

   
```
