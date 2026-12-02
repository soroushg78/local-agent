## Exception::getPrevious

Returns previous Throwable

```php
final public ThrowablenullException::getPrevious
```

Returns previous Throwable (which had been passed as the third parameter of Exception::__construct).

Returns the previous Throwable if available or `null` otherwise.

Exception::getPrevious example Looping over, and printing out, exception trace. <?php class MyCustomException extends Exception {} function doStuff() { try { throw new InvalidArgumentException("You are doing it wrong!", 112); } catch(Exception $e) { throw new MyCustomException("Something happened", 911, $e); } } try { doStuff(); } catch(Exception $e) { do { printf("%s:%d %s (%d) [%s]\n", $e->getFile(), $e->getLine(), $e->getMessage(), $e->getCode(), get_class($e)); } while($e = $e->getPrevious()); } ?> /home/bjori/ex.php:8 Something happened (911) [MyCustomException] /home/bjori/ex.php:6 You are doing it wrong! (112) [InvalidArgumentException]

Throwable::getPrevious
