## DateTime::setTimestamp

## date_timestamp_set

Sets the date and time based on an Unix timestamp

```php
public DateTimeDateTime::setTimestamp inttimestamp
```

```php
DateTimedate_timestamp_set DateTimeobject inttimestamp
```

Sets the date and time based on an Unix timestamp.

Like DateTimeImmutable::setTimestamp but works with DateTime.

The procedural version takes the DateTime object as its first argument.

- **timestamp**: Unix timestamp representing the date. Setting timestamps outside the range of is possible by using DateTimeImmutable::modify with the @ format.

Throws a DateObjectError if the object has not been correctly initialized, for example when the constructor of a child class does not call the parent constructor.
