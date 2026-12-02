## date_default_timezone_get

Gets the default timezone used by all date/time functions in a script

```php
stringdate_default_timezone_get
```

In order of preference, this function returns the default timezone by: Reading the timezone set using the date_default_timezone_set function (if any) Reading the value of the date.timezone ini option (if set)

If none of the above succeed, date_default_timezone_get will return a default timezone of UTC.

Returns a string.

Getting the default timezone <?php date_default_timezone_set('Europe/London'); if (date_default_timezone_get()) { echo 'date_default_timezone_set: ' . date_default_timezone_get() . "\n"; } if (ini_get('date.timezone')) { echo 'date.timezone: ' . ini_get('date.timezone'); } date_default_timezone_set: Europe/London date.timezone: Europe/London

Getting the abbreviation of a timezone <?php date_default_timezone_set('America/Los_Angeles'); $ts = mktime(0, 0, 0, 1, 1, 2024); echo date_default_timezone_get() . ' => ' . date('e') . ' => ' . date('T', $ts); America/Los_Angeles => America/Los_Angeles => PST

date_default_timezone_set
