## DateTime::setTime

## date_time_set

Sets the time

```php
public DateTimeDateTime::setTime inthour intminute intsecond0 intmicrosecond0
```

```php
DateTimedate_time_set DateTimeobject inthour intminute intsecond0 intmicrosecond0
```

Resets the current time of the DateTime object to a different time.

Like DateTimeImmutable::setTime but works with DateTime.

The procedural version takes the DateTime object as its first argument.

- **hour**: Hour of the time.

- **minute**: Minute of the time.

- **second**: Second of the time.

- **microsecond**: Microsecond of the time.

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.
