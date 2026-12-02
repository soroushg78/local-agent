## strncmp

Binary safe string comparison of the first n characters

```php
intstrncmp stringstring1 stringstring2 intlength
```

This function is similar to strcmp, with the difference that you can specify the (upper limit of the) number of characters from each string to be used in the comparison.

Note that this comparison is case sensitive.

string1 The first string. string2 The second string. length Number of characters to use in the comparison.

strncmp example <?php $var1 = 'Hello John'; $var2 = 'Hello Doe'; if (strncmp($var1, $var2, 5) === 0) { echo 'First 5 characters of $var1 and $var2 are equal in a case-sensitive string comparison'; } ?>

strncasecmp preg_match substr_compare strcmp strstr substr
