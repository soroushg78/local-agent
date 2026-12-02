## DateTimeImmutable::modify

Creates a new object with modified timestamp

```php
#[\NoDiscard(message: "as DateTimeImmutable::modify() does not modify the object itself")] public DateTimeImmutableDateTimeImmutable::modify stringmodifier
```

Creates a new DateTimeImmutable object with modified timestamp. The original object is not modified.

- **modifier**: 

Returns DateTimeImmutable on success.

If an invalid Date/Time string is passed, DateMalformedStringException is thrown. Previous to PHP 8.3, this was a warning.

### DateTimeImmutable::modify example

```php
<?php
$date = new DateTimeImmutable('2006-12-12');
$newDate = $date->modify('+1 day');
echo $newDate->format('Y-m-d');

   
```

### Beware when adding or subtracting months

```php
<?php
$date = new DateTimeImmutable('2000-12-31');

$newDate1 = $date->modify('+1 month');
echo $newDate1->format('Y-m-d') . "\n";

$newDate2 = $newDate1->modify('+1 month');
echo $newDate2->format('Y-m-d') . "\n";

   
```
