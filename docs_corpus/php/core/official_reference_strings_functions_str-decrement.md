## str_decrement

Decrement an alphanumeric string

```php
stringstr_decrement stringstring
```

Returns the decremented alphanumeric ASCII string.

string The input string.

Returns the decremented alphanumeric ASCII string.

A ValueError is thrown if string is empty.

A ValueError is thrown if string is not an alphanumeric ASCII string.

A ValueError is thrown if string cannot be decremented. For example, "A" or "0".

Basic str_decrement example <?php $str = 'ABC'; var_dump(str_decrement($str)); ?> string(3) "ABB"

str_decrement example with a carry <?php $str = 'ZA'; var_dump(str_decrement($str)); $str = 'AA'; var_dump(str_decrement($str)); ?> string(2) "YZ" string(1) "Z"

str_increment
