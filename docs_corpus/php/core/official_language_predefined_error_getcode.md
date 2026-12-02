## Error::getCode

Gets the error code

```php
final public intError::getCode
```

Returns the error code.

Returns the error code as int

Error::getCode example <?php try { throw new Error("Some error message", 30); } catch(Error $e) { echo "The Error code is: " . $e->getCode(); } ?> The Error code is: 30

Throwable::getCode
