## DatePeriod::getStartDate

Gets the start date

```php
public DateTimeInterfaceDatePeriod::getStartDate
```

Gets the start date of the period.

Returns a DateTimeImmutable object when the DatePeriod is initialized with a DateTimeImmutable object as the start parameter.

Returns a DateTime object otherwise.

### DatePeriod::getStartDate example

```php
<?php
$period = DatePeriod::createFromIso8601String('R7/2016-05-16T00:00:00Z/P1D');
$start = $period->getStartDate();
echo $start->format(DateTime::ISO8601);

   
```
