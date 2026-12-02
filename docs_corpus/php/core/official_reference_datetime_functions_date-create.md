## date_create

create a new DateTime object

```php
DateTimefalsedate_create stringdatetime"now" DateTimeZonenulltimezone`null`
```

This is the procedural version of DateTime::__construct.

Unlike the DateTime constructor, it will return `false` instead of an exception if the passed in datetime string is invalid.

See DateTimeImmutable::__construct.

Returns a new DateTime instance
