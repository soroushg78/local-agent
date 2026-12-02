## strnatcasecmp

Case insensitive string comparisons using a "natural order" algorithm

```php
intstrnatcasecmp stringstring1 stringstring2
```

This function implements a comparison algorithm that orders alphanumeric strings in the way a human being would. The behaviour of this function is similar to strnatcmp, except that the comparison is not case sensitive. For more information see: Martin Pool's Natural Order String Comparison page.

string1 The first string. string2 The second string.

strnatcasecmp example <?php var_dump(strnatcasecmp('Apple', 'Banana')); var_dump(strnatcasecmp('Banana', 'Apple')); var_dump(strnatcasecmp('apple', 'Apple')); ?> int(-1) int(1) int(0)

preg_match strcmp strcasecmp substr stristr strncasecmp strncmp strstr setlocale
