## DateTime::sub

## date_sub

Subtracts an amount of days, months, years, hours, minutes and seconds from a DateTime object

```php
public DateTimeDateTime::sub DateIntervalinterval
```

```php
DateTimedate_sub DateTimeobject DateIntervalinterval
```

Modifies the specified DateTime object, by subtracting the specified DateInterval object.

Like DateTimeImmutable::sub but works with DateTime.

The procedural version takes the DateTime object as its first argument.

- **interval**: A DateInterval object

Object Oriented API only: If an unsupported operation is attempted, such as using a DateInterval object representing relative time specifications such as next weekday, a DateInvalidOperationException is thrown.
