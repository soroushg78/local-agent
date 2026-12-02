## DateTimeInterface::getTimezone

## DateTimeImmutable::getTimezone

## DateTime::getTimezone

## date_timezone_get

Return time zone relative to given DateTime

```php
public DateTimeZonefalseDateTimeInterface::getTimezone
```

```php
public DateTimeZonefalseDateTimeImmutable::getTimezone
```

```php
public DateTimeZonefalseDateTime::getTimezone
```

```php
DateTimeZonefalsedate_timezone_get DateTimeInterfaceobject
```

Return time zone relative to given DateTime.

Returns a DateTimeZone object on success .

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

### DateTime::getTimezone example

```php
<?php
$date = new DateTimeImmutable("now", new DateTimeZone('Europe/London'));
$tz = $date->getTimezone();
echo $tz->getName();

   
```

```php
<?php
$date = date_create("now", timezone_open('Europe/London'));
$tz = date_timezone_get($date);
echo timezone_name_get($tz);

   
```
