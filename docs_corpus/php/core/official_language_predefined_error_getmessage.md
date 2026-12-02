## Error::getMessage

Gets the error message

```php
final public stringError::getMessage
```

Returns the error message.

Returns the error message as a string.

Error::getMessage example <?php try { throw new Error("Some error message"); } catch(Error $e) { echo $e->getMessage(); } ?> Some error message

Throwable::getMessage
