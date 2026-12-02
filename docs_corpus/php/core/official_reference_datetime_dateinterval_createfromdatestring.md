## DateInterval::createFromDateString

Sets up a DateInterval from the relative parts of the string

```php
public static DateIntervalDateInterval::createFromDateString stringdatetime
```

```php
DateIntervalfalsedate_interval_create_from_date_string stringdatetime
```

Uses the date/time parsers as used in the DateTimeImmutable constructor to create a DateInterval from the relative parts of the parsed string.

- **datetime**: A date with relative parts. Specifically, the relative formats supported by the parser used for DateTimeImmutable, DateTime, and strtotime will be used to construct the DateInterval.

To use an ISO-8601 format string like P7D, you must use the DateInterval::__construct.

Returns DateInterval on success.

Object Oriented API only: If an invalid Date/Time string is passed, DateMalformedIntervalStringException is thrown.

### Parsing valid date intervals

```php
<?php
// Each set of intervals describes the same duration.
$i = new DateInterval('P1D');
$i = DateInterval::createFromDateString('1 day');

$i = new DateInterval('P2W');
$i = DateInterval::createFromDateString('2 weeks');

$i = new DateInterval('P3M');
$i = DateInterval::createFromDateString('3 months');

$i = new DateInterval('P4Y');
$i = DateInterval::createFromDateString('4 years');

$i = new DateInterval('P1Y1D');
$i = DateInterval::createFromDateString('1 year + 1 day');

$i = new DateInterval('P1DT12H');
$i = DateInterval::createFromDateString('1 day + 12 hours');

$i = new DateInterval('PT3600S');
$i = DateInterval::createFromDateString('3600 seconds');

   
```

The intervals in a set that have a time part, such as P1DT12H and 1 day + 12 hours, are not interchangeable when they are added to a date/time object and a timezone transition falls within that time part: for an interval created with DateInterval::__construct the time part covers elapsed time, whereas for an interval created with this method it increments or decrements the individual component values. See Date/Time Arithmetic.

### Parsing combinations and negative intervals

```php
<?php
$i = DateInterval::createFromDateString('62 weeks + 1 day + 2 weeks + 2 hours + 70 minutes');
echo $i->format('%d %h %i'), "\n";

$i = DateInterval::createFromDateString('1 year - 10 days');
echo $i->format('%y %d'), "\n";

   
```

### Parsing special relative date intervals

```php
<?php
$i = DateInterval::createFromDateString('last day of next month');
var_dump($i);

$i = DateInterval::createFromDateString('last weekday');
var_dump($i);

   
```
