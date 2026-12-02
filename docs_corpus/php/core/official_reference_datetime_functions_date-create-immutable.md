## date_create_immutable

create a new DateTimeImmutable object

```php
DateTimeImmutablefalsedate_create_immutable stringdatetime"now" DateTimeZonenulltimezone`null`
```

This is the procedural version of DateTimeImmutable::__construct.

Unlike the DateTimeImmutable constructor, it will return `false` instead of an exception if the passed in datetime string is invalid.

See DateTimeImmutable::__construct.

Returns a new DateTimeImmutable instance
