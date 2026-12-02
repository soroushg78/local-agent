## vprintf

Output a formatted string

```php
intvprintf stringformat arrayvalues
```

Display array values as a formatted string according to format (which is described in the documentation for sprintf).

Operates as printf but accepts an array of arguments, rather than a variable number of arguments.

values

Returns the length of the outputted string.

vprintf: zero-padded integers <?php vprintf("%04d-%02d-%02d", explode('-', '1988-8-1')); ?> 1988-08-01

printf sprintf fprintf vsprintf vfprintf sscanf fscanf number_format date
