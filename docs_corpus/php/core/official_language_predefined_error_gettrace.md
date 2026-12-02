## Error::getTrace

Gets the stack trace

```php
final public arrayError::getTrace
```

Returns the stack trace.

Returns the stack trace as an array.

Error::getTrace example <?php function test() { throw new Error; } try { test(); } catch(Error $e) { var_dump($e->getTrace()); } ?> array(1) { [0]=> array(4) { ["file"]=> string(22) "/home/bjori/tmp/ex.php" ["line"]=> int(7) ["function"]=> string(4) "test" ["args"]=> array(0) { } } }

Throwable::getTrace
