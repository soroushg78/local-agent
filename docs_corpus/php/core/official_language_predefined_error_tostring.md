## Error::__toString

String representation of the error

```php
public stringError::__toString
```

Returns the string representation of the error.

Returns the string representation of the error.

Error::__toString example <?php try { throw new Error("Some error message"); } catch(Error $e) { echo $e; } ?> Error: Some error message in /home/bjori/tmp/ex.php:3 Stack trace: #0 {main}

Throwable::__toString
