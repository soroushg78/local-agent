## lcfirst

Make a string's first character lowercase

```php
stringlcfirst stringstring
```

Returns a string with the first character of string lowercased if that character is an ASCII character in the range "A" (0x41) to "Z" (0x5a).

string The input string.

Returns the resulting string.

lcfirst example <?php $foo = 'HelloWorld'; echo lcfirst($foo), PHP_EOL; // helloWorld $bar = 'HELLO WORLD!'; echo lcfirst($bar), PHP_EOL; // hELLO WORLD! echo lcfirst(strtoupper($bar)), PHP_EOL; // hELLO WORLD! ?>

ucfirst strtolower strtoupper ucwords
