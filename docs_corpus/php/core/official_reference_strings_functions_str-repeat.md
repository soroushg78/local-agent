## str_repeat

Repeat a string

```php
stringstr_repeat stringstring inttimes
```

Returns string repeated times times.

string The string to be repeated. times Number of times the string string should be repeated. times has to be greater than or equal to 0. If the times is set to 0, the function will return an empty string.

Returns the repeated string.

Throws a ValueError if times is less than 0.

str_repeat example <?php echo str_repeat("-=", 10); ?> -=-=-=-=-=-=-=-=-=-=

for str_pad substr_count
