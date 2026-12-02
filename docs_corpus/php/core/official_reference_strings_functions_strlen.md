## strlen

Get string length

```php
intstrlen stringstring
```

Returns the length of the given string.

string The string being measured for length.

The length of the string in bytes.

A strlen example <?php $str = 'abcdef'; echo strlen($str), PHP_EOL; // 6 $str = ' ab cd '; echo strlen($str), PHP_EOL; // 7 ?>

strlen returns the number of bytes rather than the number of characters in a string.

count grapheme_strlen iconv_strlen mb_strlen
