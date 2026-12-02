## strncasecmp

Binary safe case-insensitive string comparison of the first n characters

```php
intstrncasecmp stringstring1 stringstring2 intlength
```

This function is similar to strcasecmp, with the difference that you can specify the (upper limit of the) number of characters from each string to be used in the comparison.

string1 The first string. string2 The second string. length The length of strings to be used in the comparison.

strncasecmp example <?php $var1 = 'Hello John'; $var2 = 'hello Doe'; if (strncasecmp($var1, $var2, 5) === 0) { echo 'First 5 characters of $var1 and $var2 are equal in a case-insensitive string comparison'; } ?>

strncmp preg_match substr_compare strcasecmp stristr substr
