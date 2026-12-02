## DateTime::modify

## date_modify

Alters the timestamp

```php
public DateTimeDateTime::modify stringmodifier
```

```php
DateTimefalsedate_modify DateTimeobject stringmodifier
```

Alter the timestamp of a DateTime object by incrementing or decrementing in a format accepted by DateTimeImmutable::__construct.

- **modifier**: 

Returns DateTime on success.

Object Oriented API only: If an invalid Date/Time string is passed, DateMalformedStringException is thrown.

### DateTime::modify example

```php
<?php
$date = new DateTime('2006-12-12');
$date->modify('+1 day');
echo $date->format('Y-m-d');

   
```

```php
<?php
$date = date_create('2006-12-12');
date_modify($date, '+1 day');
echo date_format($date, 'Y-m-d');

   
```

### Beware when adding or subtracting months

```php
<?php
$date = new DateTime('2000-12-31');

$date->modify('+1 month');
echo $date->format('Y-m-d') . "\n";

$date->modify('+1 month');
echo $date->format('Y-m-d') . "\n";

   
```

### All formats of Date and Time are supported

```php
<?php
$date = new DateTime('2020-12-31');

$date->modify('July 1st, 2023');
echo $date->format('Y-m-d H:i') . "\n";

$date->modify('Monday next week');
echo $date->format('Y-m-d H:i') . "\n";

$date->modify('17:30');
echo $date->format('Y-m-d H:i') . "\n";

   
```
