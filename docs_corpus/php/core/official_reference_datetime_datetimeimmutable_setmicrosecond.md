## DateTimeImmutable::setMicrosecond

Sets microsecond part of the time

```php
#[\NoDiscard(message: "as DateTimeImmutable::setMicrosecond() does not modify the object itself")] public staticDateTimeImmutable::setMicrosecond intmicrosecond
```

Returns a new DateTimeImmutable object constructed from the old one, with modified microsecond part.

- **microsecond**: The microsecond value to set (0 to 999999).

If the microsecond is outside the range [0, 999999], a DateRangeError is thrown.

### DateTimeImmutable::setMicrosecond example

```php
<?php
$date = DateTimeImmutable::createFromTimestamp(123.456789);
echo $date->format('Y-m-d H:i:s.u') . PHP_EOL;
$date = $date->setMicrosecond(987654);
echo $date->format('Y-m-d H:i:s.u') . PHP_EOL;
?>

   
```
