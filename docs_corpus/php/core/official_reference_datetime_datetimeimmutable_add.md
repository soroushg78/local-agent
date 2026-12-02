## DateTimeImmutable::add

Returns a new object, with added amount of days, months, years, hours, minutes and seconds

```php
#[\NoDiscard(message: "as DateTimeImmutable::add() does not modify the object itself")] public DateTimeImmutableDateTimeImmutable::add DateIntervalinterval
```

Creates a new DateTimeImmutable object, and adds the specified DateInterval object to this, to represent the new value.

- **interval**: A DateInterval object

### DateTimeImmutable::add example

```php
<?php
$date = new DateTimeImmutable('2000-01-01');
$newDate = $date->add(new DateInterval('P10D'));
echo $newDate->format('Y-m-d') . "\n";
?>

   
```

### Further DateTimeImmutable::add examples

```php
<?php
$date = new DateTimeImmutable('2000-01-01');
$newDate = $date->add(new DateInterval('PT10H30S'));
echo $newDate->format('Y-m-d H:i:s') . "\n";

$date = new DateTimeImmutable('2000-01-01');
$newDate = $date->add(new DateInterval('P7Y5M4DT4H3M2S'));
echo $newDate->format('Y-m-d H:i:s') . "\n";
?>

   
```

### Beware when adding months

```php
<?php
$date = new DateTimeImmutable('2000-12-31');
$interval = new DateInterval('P1M');

$newDate1 = $date->add($interval);
echo $newDate1->format('Y-m-d') . "\n";

$newDate2 = $newDate1->add($interval);
echo $newDate2->format('Y-m-d') . "\n";
?>

   
```
