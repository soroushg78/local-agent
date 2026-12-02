## DateTimeZone::getTransitions

## timezone_transitions_get

Returns all transitions for the timezone

```php
public arrayfalseDateTimeZone::getTransitions inttimestampBeginPHP_INT_MIN inttimestampEnd2147483647
```

```php
arrayfalsetimezone_transitions_get DateTimeZoneobject inttimestampBeginPHP_INT_MIN inttimestampEnd2147483647
```

timestampBegin Begin timestamp. timestampEnd End timestamp.

Returns a numerically indexed array of transition arrays on success, . DateTimeZone objects wrapping type 1 (UTC offsets) and type 2 (abbreviations) do not contain any transitions, and calling this method on them will return `false`.

If timestampBegin is given, the first entry in the returned array will contain a transition element at the time of timestampBegin.

Transition Array Structure Key Type Description ts int Unix timestamp time string DateTimeInterface::ISO8601_EXPANDED (PHP 8.2 and later), or DateTimeInterface::ISO8601 (PHP 8.1 and lower) time string offset int Offset to UTC in seconds isdst bool Whether daylight saving time is active abbr string Timezone abbreviation

A timezone_transitions_get example <?php $timezone = new DateTimeZone("Europe/London"); $transitions = $timezone->getTransitions(); print_r(array_slice($transitions, 0, 3)); ?> Array ( [0] => Array ( [ts] => -2147483648 [time] => 1901-12-13T20:45:52+00:00 [offset] => -75 [isdst] => [abbr] => LMT ) [1] => Array ( [ts] => 442304971 [time] => 1847-12-01T00:01:15+00:00 [offset] => 0 [isdst] => [abbr] => GMT ) [2] => Array ( [ts] => -1691964000 [time] => 1916-05-21T02:00:00+00:00 [offset] => 3600 [isdst] => 1 [abbr] => BST ) ) A timezone_transitions_get example with timestampBegin set <?php $timezone = new DateTimeZone("Europe/London"); $transitions = $timezone->getTransitions(time()); print_r(array_slice($transitions, 0, 3)); ?> Array ( [0] => Array ( [ts] => 1759058251 [time] => 2025-09-28T11:17:31+00:00 [offset] => 3600 [isdst] => 1 [abbr] => BST ) [1] => Array ( [ts] => 1761440400 [time] => 2025-10-26T01:00:00+00:00 [offset] => 0 [isdst] => [abbr] => GMT ) [2] => Array ( [ts] => 1774746000 [time] => 2026-03-29T01:00:00+00:00 [offset] => 3600 [isdst] => 1 [abbr] => BST ) )
