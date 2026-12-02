## DateTimeZone::getName

## timezone_name_get

Returns the name of the timezone

```php
public stringDateTimeZone::getName
```

```php
stringtimezone_name_get DateTimeZoneobject
```

Returns the name of the timezone.

- **object**: The DateTimeZone for which to get a name.

Depending on zone type, UTC offset (type 1), timezone abbreviation (type 2), and timezone identifiers as published in the IANA timezone database (type 3), the descriptor string to create a new DateTimeZone object with the same offset and/or rules. For example 02:00, CEST, or one of the timezone names in the list of timezones.
