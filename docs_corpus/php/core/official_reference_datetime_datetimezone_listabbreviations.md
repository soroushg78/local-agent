## DateTimeZone::listAbbreviations

## timezone_abbreviations_list

Returns associative array containing dst, offset and the timezone name

```php
public static arrayDateTimeZone::listAbbreviations
```

```php
arraytimezone_abbreviations_list
```

The returned list of abbreviations includes all historical use of abbreviations, which can lead to correct, but confusing entries. There are also conflicts, as PST is used both in the US and in the Philippines.

The list that this function returns is therefore not suitable for building an array with options to present a choice of timezone to users.

The data for this function are precompiled for performance reasons, and are not updated when using a newer timezonedb.

Returns the array of timezone abbreviations.

A timezone_abbreviations_list example <?php $timezone_abbreviations = DateTimeZone::listAbbreviations(); print_r($timezone_abbreviations["acst"]); Array ( [0] => Array ( [dst] => [offset] => 34200 [timezone_id] => Australia/Adelaide ) [1] => Array ( [dst] => [offset] => 34200 [timezone_id] => Australia/Broken_Hill ) [2] => Array ( [dst] => [offset] => 34200 [timezone_id] => Australia/Darwin ) [3] => Array ( [dst] => [offset] => 34200 [timezone_id] => Australia/North ) [4] => Array ( [dst] => [offset] => 34200 [timezone_id] => Australia/South ) [5] => Array ( [dst] => [offset] => 34200 [timezone_id] => Australia/Yancowinna ) )

timezone_identifiers_list
