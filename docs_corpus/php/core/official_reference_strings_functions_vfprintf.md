## vfprintf

Write a formatted string to a stream

```php
intvfprintf resourcestream stringformat arrayvalues
```

Write a string produced according to format to the stream resource specified by stream.

Operates as fprintf but accepts an array of arguments, rather than a variable number of arguments.

stream values

Returns the length of the outputted string.

vfprintf: zero-padded integers <?php if (!($fp = fopen('date.txt', 'w'))) return; $year = 2025; $month = 5; $day = 6; vfprintf($fp, "%04d-%02d-%02d", array($year, $month, $day)); // will write the formatted ISO date to date.txt ?>

printf sprintf fprintf vprintf vsprintf sscanf fscanf number_format date
