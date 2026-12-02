## str_increment

Increment an alphanumeric string

```php
stringstr_increment stringstring
```

Returns the incremented alphanumeric ASCII string.

string The input string.

Returns the incremented alphanumeric ASCII string.

A ValueError is thrown if string is empty.

A ValueError is thrown if string is not an alphanumeric ASCII string.

Basic str_increment example <?php $str = 'ABC'; var_dump(str_increment($str)); ?> string(3) "ABD"

str_increment example with a carry <?php $str = 'DZ'; var_dump(str_increment($str)); $str = 'ZZ'; var_dump(str_increment($str)); ?> string(2) "EA" string(3) "AAA"

str_decrement
