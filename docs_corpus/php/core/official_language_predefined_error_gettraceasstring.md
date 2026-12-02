## Error::getTraceAsString

Gets the stack trace as a string

```php
final public stringError::getTraceAsString
```

Returns the stack trace as a string.

Returns the stack trace as a string.

Error::getTraceAsString example <?php function test() { throw new Error; } try { test(); } catch(Error $e) { echo $e->getTraceAsString(); } ?> #0 /home/bjori/tmp/ex.php(7): test() #1 {main}

Throwable::getTraceAsString
