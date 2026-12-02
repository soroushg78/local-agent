## DateTime::createFromTimestamp

Creates an instance from a Unix timestamp

```php
public static staticDateTime::createFromTimestamp intfloattimestamp
```

Creates an instance from a Unix timestamp.

The timezone of the returned object is always the UTC offset +00:00, as with new DateTime('@' . $timestamp). The default timezone, as returned by date_default_timezone_get, is not used. To get the date and time in another timezone, call DateTime::setTimezone on the returned object.

- **timestamp**: Unix timestamp representing the date. A `float` value is also accepted which allows for microsecond precision.

Returns a new DateTime instance.

If the timestamp is outside the range [PHP_INT_MIN, PHP_INT_MAX], a DateRangeError is thrown.

### DateTime::createFromTimestamp example

```php
<?php
$date = DateTime::createFromTimestamp(123.456789);
echo $date->format('Y-m-d H:i:s.u');
?>

   
```

### Converting the result to the default timezone

```php
<?php
date_default_timezone_set('Europe/Amsterdam');

$date = DateTime::createFromTimestamp(1700000000);
echo $date->format('Y-m-d H:i:s P e'), "\n";

$date->setTimezone(new DateTimeZone(date_default_timezone_get()));
echo $date->format('Y-m-d H:i:s P e'), "\n";
?>

   
```
