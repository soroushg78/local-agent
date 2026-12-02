## Exception::getMessage

Gets the Exception message

```php
final public stringException::getMessage
```

Returns the Exception message.

Returns the Exception message as a string.

Exception::getMessage example <?php try { throw new Exception("Some error message"); } catch(Exception $e) { echo $e->getMessage(); } ?> Some error message

Throwable::getMessage
