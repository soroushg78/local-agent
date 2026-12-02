## Exception::getLine

Gets the line in which the exception was created

```php
final public intException::getLine
```

Get line number where the exception was created.

Returns the line number where the exception was created.

Exception::getLine example <?php try { throw new Exception("Some error message"); } catch(Exception $e) { echo "The exception was created on line: " . $e->getLine(); } ?> The exception was created on line: 3

Throwable::getLine
