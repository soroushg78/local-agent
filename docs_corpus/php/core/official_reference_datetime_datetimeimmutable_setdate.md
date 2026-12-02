## DateTimeImmutable::setDate

Sets the date

```php
#[\NoDiscard(message: "as DateTimeImmutable::setDate() does not modify the object itself")] public DateTimeImmutableDateTimeImmutable::setDate intyear intmonth intday
```

Returns a new DateTimeImmutable object with the current date of the DateTimeImmutable object set to the given date.

- **year**: Year of the date.

- **month**: Month of the date.

- **day**: Day of the date.

### DateTimeImmutable::setDate example

```php
<?php
$date = new DateTimeImmutable();
$newDate = $date->setDate(2001, 2, 3);
echo $newDate->format('Y-m-d');

   
```

### Values exceeding ranges are added to their parent values

```php
<?php
$date = new DateTimeImmutable();

$newDate = $date->setDate(2001, 2, 28);
echo $newDate->format('Y-m-d') . "\n";

$newDate = $date->setDate(2001, 2, 29);
echo $newDate->format('Y-m-d') . "\n";

$newDate = $date->setDate(2001, 14, 3);
echo $newDate->format('Y-m-d') . "\n";

   
```
