## DateTimeInterface::getTimestamp

## DateTimeImmutable::getTimestamp

## DateTime::getTimestamp

## date_timestamp_get

Gets the Unix timestamp

```php
public intDateTimeInterface::getTimestamp
```

```php
public intDateTimeImmutable::getTimestamp
```

```php
public intDateTime::getTimestamp
```

```php
intdate_timestamp_get DateTimeInterfaceobject
```

Gets the Unix timestamp.

Returns the Unix timestamp representing the date.

If the timestamp cannot be represented as , a DateRangeError is thrown. Prior to PHP 8.3.0, a ValueError is thrown. And, prior to PHP 8.0.0, `false` was returned in this case. Still, the timestamp can be retrieved as `string` by using DateTimeInterface::format with the U format.

### DateTime::getTimestamp example

```php
<?php
$date = new DateTimeImmutable();
echo $date->getTimestamp();

   
```

```php
<?php
$date = date_create();
echo date_timestamp_get($date);

   
```

If you need to retrieve the timestamp with millisecond or microsecond resolution, then you can use the DateTimeInterface::format function.

### Retrieving timestamp with milli and microsecond resolution

```php
<?php
$date = new DateTimeImmutable();
$milli = (int) $date->format('Uv'); // Timestamp in milliseconds
$micro = (int) $date->format('Uu'); // Timestamp in microseconds

echo $milli, "\n", $micro, "\n";

   
```
