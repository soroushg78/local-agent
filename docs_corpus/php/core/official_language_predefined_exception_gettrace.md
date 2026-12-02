## Exception::getTrace

Gets the stack trace

```php
final public arrayException::getTrace
```

Returns the Exception stack trace.

Returns the Exception stack trace as an array.

Exception::getTrace example <?php function test() { throw new Exception; } try { test(); } catch(Exception $e) { var_dump($e->getTrace()); } ?> array(1) { [0]=> array(4) { ["file"]=> string(22) "/home/bjori/tmp/ex.php" ["line"]=> int(7) ["function"]=> string(4) "test" ["args"]=> array(0) { } } }

Throwable::getTrace
