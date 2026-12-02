## DateTime::setMicrosecond

Sets microsecond part of the time

```php
public staticDateTime::setMicrosecond intmicrosecond
```

Sets microsecond part of the time.

Like DateTimeImmutable::setMicrosecond but works with DateTime.

- **microsecond**: The microsecond value to set (0 to 999999).

If the microsecond is outside the range [0, 999999], a DateRangeError is thrown.

### DateTime::setMicrosecond example

```php
<?php
$date = DateTime::createFromTimestamp(123.456789);
echo $date->format('Y-m-d H:i:s.u') . PHP_EOL;
$date->setMicrosecond(987654);
echo $date->format('Y-m-d H:i:s.u') . PHP_EOL;
?>

   
```
