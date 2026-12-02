## strripos

Find the position of the last occurrence of a case-insensitive substring in a string

```php
intfalsestrripos stringhaystack stringneedle intoffset0
```

Find the numeric position of the last occurrence of needle in the haystack string.

Unlike strrpos, strripos is case-insensitive.

haystack The string to search in. needle The string to search for. offset If zero or positive, the search is performed left to right skipping the first offset bytes of the haystack. If negative, the search is performed right to left skipping the last offset bytes of the haystack and searching for the first occurrence of needle. This is effectively looking for the last occurrence of needle before the last offset bytes.

Returns the position where the needle exists relative to the beginning of the haystack string (independent of search direction or offset). String positions start at 0, and not 1.

Returns `false` if the needle was not found.

If offset is greater than the length of haystack, a ValueError will be thrown.

A simple strripos example <?php $haystack = 'ababcd'; $needle = 'aB'; $pos = strripos($haystack, $needle); if ($pos === false) { echo "Sorry, we did not find `$needle` in `$haystack`"; } else { echo "Congratulations!\n"; echo "We found the last `$needle` in `$haystack` at position `$pos`"; } ?> Congratulations! We found the last `aB` in `ababcd` at position `2`

strpos stripos strrpos strrchr stristr substr
