## strcmp

Binary safe string comparison

```php
intstrcmp stringstring1 stringstring2
```

Note that this comparison is case sensitive. For case-insensitive comparison, see strcasecmp.

Note that this comparison is not locale aware. For locale aware comparison see strcoll or Collator::compare

string1 The first string. string2 The second string.

strcmp example <?php $var1 = "Hello"; $var2 = "hello"; if (strcmp($var1, $var2) !== 0) { echo '$var1 is not equal to $var2 in a case sensitive string comparison'; } ?>

Full string comparison strcasecmp Collator::compare strcoll Partial string comparison substr_compare strncmp strstr Similar / other string comparison preg_match levenshtein metaphone similar_text soundex
