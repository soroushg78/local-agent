## DateTimeImmutable::setTimezone

Sets the time zone

```php
#[\NoDiscard(message: "as DateTimeImmutable::setTimezone() does not modify the object itself")] public DateTimeImmutableDateTimeImmutable::setTimezone DateTimeZonetimezone
```

Returns a new DateTimeImmutable object with a new timezone set.

- **timezone**: A DateTimeZone object representing the desired time zone.

Returns a new modified DateTimeImmutable object for method chaining. The underlying point-in-time is not changed when calling this method.

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

### DateTimeImmutable::setTimeZone example

```php
<?php
$date = new DateTimeImmutable('2000-01-01', new DateTimeZone('Pacific/Nauru'));
echo $date->format('Y-m-d H:i:sP') . "\n";

$newDate = $date->setTimezone(new DateTimeZone('Pacific/Chatham'));
echo $newDate->format('Y-m-d H:i:sP') . "\n";
?>

   
```
