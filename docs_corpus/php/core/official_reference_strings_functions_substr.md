## substr

Return part of a string

```php
stringsubstr stringstring intoffset intnulllength`null`
```

Returns the portion of string specified by the offset and length parameters.

string The input string. offset If offset is non-negative, the returned string will start at the offset'th position in string, counting from zero. For instance, in the string 'abcdef', the character at position 0 is 'a', the character at position 2 is 'c', and so forth. If offset is negative, the returned string will start at the offset'th character from the end of string. If string is less than offset characters long, an empty string will be returned. Using a negative offset <?php echo substr("abcdef", -1), PHP_EOL; // returns "f" echo substr("abcdef", -2), PHP_EOL; // returns "ef" echo substr("abcdef", -3, 1), PHP_EOL; // returns "d" ?> length If length is given and is positive, the string returned will contain at most length characters beginning from offset (depending on the length of string). If length is given and is negative, then that many characters will be omitted from the end of string. If offset denotes the position of this truncation or beyond, an empty string will be returned. If length is given and is 0, an empty string will be returned. If length is omitted or `null`, the substring starting from offset until the end of the string will be returned. Using a negative length <?php echo substr("abcdef", 0, -1), PHP_EOL; // returns "abcde" echo substr("abcdef", 2, -1), PHP_EOL; // returns "cde" echo substr("abcdef", 4, -4), PHP_EOL; // returns ""; prior to PHP 8.0.0, false was returned echo substr("abcdef", -3, -1), PHP_EOL; // returns "de" ?>

Returns the extracted part of string, or an empty string.

Basic substr usage <?php echo substr('abcdef', 1), PHP_EOL; // bcdef echo substr("abcdef", 1, null), PHP_EOL; // bcdef; prior to PHP 8.0.0, empty string was returned echo substr('abcdef', 1, 3), PHP_EOL; // bcd echo substr('abcdef', 0, 4), PHP_EOL; // abcd echo substr('abcdef', 0, 8), PHP_EOL; // abcdef echo substr('abcdef', -1, 1), PHP_EOL; // f // Accessing single characters in a string // can also be achieved using "square brackets" $string = 'abcdef'; echo $string[0], PHP_EOL; // a echo $string[3], PHP_EOL; // d echo $string[strlen($string)-1], PHP_EOL; // f ?> substr casting behaviour <?php class apple { public function __toString() { return "green"; } } echo "1) ", var_export(substr("pear", 0, 2), true), PHP_EOL; echo "2) ", var_export(substr(54321, 0, 2), true), PHP_EOL; echo "3) ", var_export(substr(new apple(), 0, 2), true), PHP_EOL; echo "4) ", var_export(substr(true, 0, 1), true), PHP_EOL; echo "5) ", var_export(substr(false, 0, 1), true), PHP_EOL; echo "6) ", var_export(substr("", 0, 1), true), PHP_EOL; echo "7) ", var_export(substr(1.2e3, 0, 4), true), PHP_EOL; ?> 1) 'pe' 2) '54' 3) 'gr' 4) '1' 5) '' 6) '' 7) '1200' Invalid Character Range If an invalid character range is requested, substr returns an empty string as of PHP 8.0.0; previously, `false` was returned instead. <?php var_dump(substr('a', 2)); ?> string(0) "" bool(false)

strrchr substr_replace preg_match trim mb_substr wordwrap String access and modification by character
