## time

Return current Unix timestamp

```php
inttime
```

Returns the current time measured in the number of seconds since the Unix Epoch (January 1 1970 00:00:00 GMT).

Unix timestamps do not contain any information with regards to any local timezone. It is recommended to use the DateTimeImmutable class for handling date and time information in order to avoid the pitfalls that come with just Unix timestamps.

Returns the current timestamp.

time example <?php echo 'Now: '. time(); Now: 1660338149

Timestamp of the start of the request is available in $_SERVER['REQUEST_TIME'].

DateTimeImmutable date microtime
