## stristr

Case-insensitive strstr

```php
stringfalsestristr stringhaystack stringneedle boolbefore_needle`false`
```

Returns all of haystack starting from and including the first occurrence of needle to the end.

haystack The string to search in needle The string to search for. before_needle If `true`, stristr returns the part of the haystack before the first occurrence of the needle (excluding needle).

needle and haystack are examined in a case-insensitive manner.

Returns the matched substring. If needle is not found, returns `false`.

8.0.0 Passing an as needle is no longer supported. 7.3.0 Passing an as needle has been deprecated.

stristr example <?php $email = 'USER@EXAMPLE.com'; echo stristr($email, 'e'), PHP_EOL; // outputs ER@EXAMPLE.com echo stristr($email, 'e', true), PHP_EOL; // outputs US ?>

Testing if a string is found or not <?php $string = 'Hello World!'; if (stristr($string, 'earth') === FALSE) { echo '"earth" not found in string'; } // outputs: "earth" not found in string ?>

strstr strrchr stripos strpbrk preg_match
