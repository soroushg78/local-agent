## vsprintf

Return a formatted string

```php
stringvsprintf stringformat arrayvalues
```

Operates as sprintf but accepts an array of arguments, rather than a variable number of arguments.

values

Return array values as a formatted string according to format.

vsprintf: zero-padded integers <?php print vsprintf("%04d-%02d-%02d", explode('-', '1988-8-1')); ?> 1988-08-01

printf sprintf fprintf vprintf vfprintf sscanf fscanf number_format date
