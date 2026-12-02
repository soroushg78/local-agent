## Error::__clone

Clone the error

```php
private voidError::__clone
```

Errors do not support cloning; this method exists only to prevent it.

Errors cannot be cloned, whether they are instances of Error or of a subclass. Attempting to clone an error throws an Error, which may be caught.

Attempting to clone an error throws an Error with the following message: Trying to clone an uncloneable object of class ClassName.
