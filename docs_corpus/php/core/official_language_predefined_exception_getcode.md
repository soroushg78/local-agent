## Exception::getCode

Gets the Exception code

```php
final public intException::getCode
```

Returns the Exception code.

Returns the exception code as int in Exception but possibly as other type in Exception descendants (for example as string in PDOException).

Exception::getCode example <?php try { throw new Exception("Some error message", 30); } catch(Exception $e) { echo "The exception code is: " . $e->getCode(); } ?> The exception code is: 30

Throwable::getCode
