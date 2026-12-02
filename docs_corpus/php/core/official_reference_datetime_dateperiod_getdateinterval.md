## DatePeriod::getDateInterval

Gets the interval

```php
public DateIntervalDatePeriod::getDateInterval
```

Gets a DateInterval object representing the interval used for the period.

Returns a DateInterval object

### DatePeriod::getDateInterval example

```php
<?php
$period = DatePeriod::createFromIso8601String('R7/2016-05-16T00:00:00Z/P1D');
$interval = $period->getDateInterval();
echo $interval->format('%d day');

   
```
