## DateTimeInterface::getOffset

## DateTimeImmutable::getOffset

## DateTime::getOffset

## date_offset_get

Returns the timezone offset

```php
public intDateTimeInterface::getOffset
```

```php
public intDateTimeImmutable::getOffset
```

```php
public intDateTime::getOffset
```

```php
intdate_offset_get DateTimeInterfaceobject
```

Returns the timezone offset.

Returns the timezone offset in seconds from UTC on success.

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.

### DateTime::getOffset example

```php
<?php
$winter = new DateTimeImmutable('2010-12-21', new DateTimeZone('America/New_York'));
$summer = new DateTimeImmutable('2008-06-21', new DateTimeZone('America/New_York'));

echo $winter->getOffset() . "\n";
echo $summer->getOffset() . "\n";

   
```

```php
<?php
$winter = date_create('2010-12-21', timezone_open('America/New_York'));
$summer = date_create('2008-06-21', timezone_open('America/New_York'));

echo date_offset_get($winter) . "\n";
echo date_offset_get($summer) . "\n";

   
```

Note: -18000 = -5 hours, -14400 = -4 hours.
