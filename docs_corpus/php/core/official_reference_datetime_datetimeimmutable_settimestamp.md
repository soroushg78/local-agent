## DateTimeImmutable::setTimestamp

Sets the date and time based on a Unix timestamp

```php
#[\NoDiscard(message: "as DateTimeImmutable::setTimestamp() does not modify the object itself")] public DateTimeImmutableDateTimeImmutable::setTimestamp inttimestamp
```

Returns a new DateTimeImmutable object constructed from the old one, with the date and time set based on an Unix timestamp.

- **timestamp**: Unix timestamp representing the date. Setting timestamps outside the range of is possible by using DateTimeImmutable::modify with the @ format.

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

### DateTimeImmutable::setTimestamp example

```php
<?php
$date = new DateTimeImmutable();
echo $date->format('U = Y-m-d H:i:s') . "\n";

$newDate = $date->setTimestamp(1171502725);
echo $newDate->format('U = Y-m-d H:i:s') . "\n";

   
```
