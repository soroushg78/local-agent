## Exception::getTraceAsString

Gets the stack trace as a string

```php
final public stringException::getTraceAsString
```

Returns the Exception stack trace as a string.

Returns the Exception stack trace as a string.

Exception::getTraceAsString example <?php function test() { throw new Exception; } try { test(); } catch(Exception $e) { echo $e->getTraceAsString(); } ?> #0 /home/bjori/tmp/ex.php(7): test() #1 {main}

Throwable::getTraceAsString
