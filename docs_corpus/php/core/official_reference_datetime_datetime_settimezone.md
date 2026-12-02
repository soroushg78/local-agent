## DateTime::setTimezone

## date_timezone_set

Sets the time zone for the DateTime object

```php
public DateTimeDateTime::setTimezone DateTimeZonetimezone
```

```php
DateTimedate_timezone_set DateTimeobject DateTimeZonetimezone
```

Sets a new timezone for a DateTime object.

Like DateTimeImmutable::setTimezone but works with DateTime.

The procedural version takes the DateTime object as its first argument.

- **timezone**: A DateTimeZone object representing the desired time zone.

Returns the DateTime object for method chaining. The underlying point-in-time is not changed when calling this method.

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

### DateTime::setTimeZone example

```php
<?php
$date = new DateTime('2000-01-01', new DateTimeZone('Pacific/Nauru'));
echo $date->format('Y-m-d H:i:sP') . "\n";

$date->setTimezone(new DateTimeZone('Pacific/Chatham'));
echo $date->format('Y-m-d H:i:sP') . "\n";

   
```

```php
<?php
$date = date_create('2000-01-01', timezone_open('Pacific/Nauru'));
echo date_format($date, 'Y-m-d H:i:sP') . "\n";

date_timezone_set($date, timezone_open('Pacific/Chatham'));
echo date_format($date, 'Y-m-d H:i:sP') . "\n";

   
```
