## Error::getFile

Gets the file in which the error occurred

```php
final public stringError::getFile
```

Get the name of the file the error occurred.

Returns the filename in which the error occurred.

Error::getFile example <?php try { throw new Error; } catch(Error $e) { echo $e->getFile(); } ?> /home/bjori/tmp/ex.php

Throwable::getFile
