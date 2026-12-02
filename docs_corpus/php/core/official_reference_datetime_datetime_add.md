## DateTime::add

## date_add

Modifies a DateTime object, with added amount of days, months, years, hours, minutes and seconds

```php
public DateTimeDateTime::add DateIntervalinterval
```

```php
DateTimedate_add DateTimeobject DateIntervalinterval
```

Adds the specified DateInterval object to the specified DateTime object.

Like DateTimeImmutable::add but works with DateTime.

The procedural version takes the DateTime object as its first argument.

- **interval**: A DateInterval object
