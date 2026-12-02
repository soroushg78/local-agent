## DateTime::setISODate

## date_isodate_set

Sets the ISO date

```php
public DateTimeDateTime::setISODate intyear intweek intdayOfWeek1
```

```php
DateTimedate_isodate_set DateTimeobject intyear intweek intdayOfWeek1
```

Set a date according to the ISO 8601 standard - using weeks and day offsets rather than specific dates.

Like DateTimeImmutable::setISODate but works with DateTime.

The procedural version takes the DateTime object as its first argument.

- **year**: Year of the date.

- **week**: Week of the date.

- **dayOfWeek**: Offset from the first day of the week.

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.
