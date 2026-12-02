## Exception::__clone

Clone the exception

```php
private voidException::__clone
```

Exceptions do not support cloning; this method exists only to prevent it.

Exceptions cannot be cloned, whether they are instances of Exception or of a subclass. Attempting to clone an exception throws an Error, which may be caught.

Attempting to clone an exception throws an Error with the following message: Trying to clone an uncloneable object of class ClassName.
