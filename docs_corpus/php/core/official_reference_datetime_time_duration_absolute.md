## Time\Duration::absolute

Returns the absolute value of the duration

```php
public Time\DurationTime\Duration::absolute
```

Returns the absolute value of the duration, that is, a duration with the same Time\Duration::$seconds and Time\Duration::$nanoseconds values whose Time\Duration::$negative property is `false`.

Returns a non-negative Time\Duration object.

### Time\Duration::absolute example

```php
<?php
$difference = \Time\Duration::fromSeconds(10)->sub(\Time\Duration::fromSeconds(25));

var_dump($difference->negative);
var_dump($difference->absolute());

   
```
