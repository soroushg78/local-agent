## gmstrftime

Format a GMT/UTC time/date according to locale settings

```php
#[\Deprecated(since: '8.1', message: 'use IntlDateFormatter::format() instead')] stringfalsegmstrftime stringformat intnulltimestamp`null`
```

Behaves the same as strftime except that the time returned is Greenwich Mean Time (GMT). For example, when run in Eastern Standard Time (GMT -0500), the first line below prints "Dec 31 1998 20:00:00", while the second prints "Jan 01 1999 01:00:00".

This function depends on operating system locale information, which might be inconsistent with each other, or not available at all. Instead use the IntlDateFormatter::format method.

format See description in strftime.

Returns a string formatted according to the given format string using the given timestamp or the current local time if no timestamp is given. Month and weekday names and other language dependent strings respect the current locale set with setlocale. On failure, `false` is returned.

8.0.0 timestamp is nullable now.

### gmstrftime example

```php
<?php

setlocale(LC_TIME, 'es_ES.UTF-8');
date_default_timezone_set('EST');

echo strftime("%B %d %Y %H:%M:%S",   mktime(20, 0, 0, 12, 31, 98)) . "\n";
echo gmstrftime("%B %d %Y %H:%M:%S", mktime(20, 0, 0, 12, 31, 98));

   
```

IntlDateFormatter::format DateTimeInterface::format strftime
