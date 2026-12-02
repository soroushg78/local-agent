## stripcslashes

Un-quote string quoted with addcslashes

```php
stringstripcslashes stringstring
```

Returns a string with backslashes stripped off. Recognizes C-like \n, \r ..., octal and hexadecimal representation.

string The string to be unescaped.

Returns the unescaped string.

stripcslashes example <?php var_dump(stripcslashes('I\'d have a coffee.\nNot a problem.') === "I'd have a coffee. Not a problem."); // true ?>

addcslashes
