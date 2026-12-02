## Error::getLine

Gets the line in which the error occurred

```php
final public intError::getLine
```

Get line number where the error occurred.

Returns the line number where the error occurred.

Error::getLine example <?php try { throw new Error("Some error message"); } catch(Error $e) { echo "The error was created on line: " . $e->getLine(); } ?> The error was created on line: 3

Throwable::getLine
