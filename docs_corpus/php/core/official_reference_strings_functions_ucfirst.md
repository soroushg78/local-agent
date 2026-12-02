## ucfirst

Make a string's first character uppercase

```php
stringucfirst stringstring
```

Returns a string with the first character of string capitalized, if that character is an ASCII character in the range from "a" (0x61) to "z" (0x7a).

string The input string.

Returns the resulting string.

ucfirst example <?php $foo = 'hello world!'; echo ucfirst($foo), PHP_EOL; // Hello world! $bar = 'HELLO WORLD!'; echo ucfirst($bar), PHP_EOL; // HELLO WORLD! echo ucfirst(strtolower($bar)), PHP_EOL; // Hello world! ?>

lcfirst strtolower strtoupper ucwords mb_convert_case
