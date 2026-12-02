## Exception::__toString

String representation of the exception

```php
public stringException::__toString
```

Returns the string representation of the exception.

Returns the string representation of the exception.

Exception::__toString example <?php try { throw new Exception("Some error message"); } catch(Exception $e) { echo $e; } ?> exception 'Exception' with message 'Some error message' in /home/bjori/tmp/ex.php:3 Stack trace: #0 {main}

Throwable::__toString
