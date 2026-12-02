## strrchr

Find the last occurrence of a character in a string

```php
stringfalsestrrchr stringhaystack stringneedle boolbefore_needle`false`
```

This function returns the portion of haystack which starts at the last occurrence of needle and goes until the end of haystack.

haystack The string to search in needle If needle contains more than one character, only the first is used. This behavior is different from that of strstr. before_needle If `true`, strrchr returns the part of the haystack before the last occurrence of the needle (excluding the needle).

This function returns the portion of string, or `false` if needle is not found.

strrchr example <?php $ext = strrchr('somefile.txt', '.'); echo "file extension: $ext \n"; $ext = $ext ? strtolower(substr($ext, 1)) : ''; echo "file extension: $ext"; ?> file extension: .txt file extension: txt

strstr strrpos
