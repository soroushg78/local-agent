## gettimeofday

Get current time

```php
arrayfloatgettimeofday boolas_float`false`
```

This is an interface to gettimeofday(2). It returns an associative array containing the data returned from the system call.

as_float When set to `true`, a float instead of an array is returned.

By default an array is returned. If as_float is set, then a float is returned.

Array keys: "sec" - seconds since the Unix Epoch "usec" - microseconds "minuteswest" - minutes west of Greenwich "dsttime" - type of dst correction

gettimeofday example <?php print_r(gettimeofday()); echo gettimeofday(true); Array ( [sec] => 1073504408 [usec] => 238215 [minuteswest] => 0 [dsttime] => 1 ) 1073504408.23910
