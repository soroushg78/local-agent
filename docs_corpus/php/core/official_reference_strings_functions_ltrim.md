## ltrim

Strip whitespace (or other characters) from the beginning of a string

```php
stringltrim stringstring stringcharacters" \f\n\r\t\v\x00"
```

Strip whitespace (or other characters) from the beginning of a string.

Without the second parameter, ltrim will strip these characters:

- **string**: The input string.

- **characters**: 

This function returns a string with whitespace stripped from the beginning of string.

Usage example of ltrim <?php $text = "\t\tThese are a few words :) ... "; $binary = "\x09Example string\x0A"; $hello = "Hello World"; var_dump($text, $binary, $hello); print "\n"; $trimmed = ltrim($text); var_dump($trimmed); $trimmed = ltrim($text, " \t."); var_dump($trimmed); $trimmed = ltrim($hello, "Hdle"); var_dump($trimmed); // trim the ASCII control characters at the beginning of $binary // (from 0 to 31 inclusive) $clean = ltrim($binary, "\x00..\x1F"); var_dump($clean); ?> string(32) " These are a few words :) ... " string(16) " Example string " string(11) "Hello World" string(30) "These are a few words :) ... " string(30) "These are a few words :) ... " string(7) "o World" string(15) "Example string "
