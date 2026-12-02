## CallbackFilterIterator::accept

Calls the callback with the current value, the current key and the inner iterator as arguments

```php
public boolCallbackFilterIterator::accept
```

This method calls the callback with the current value, current key and the inner iterator.

The callback is expected to return `true` if the current item is to be accepted, or `false` otherwise.

Returns `true` to accept the current item, or `false` otherwise.

CallbackFilterIterator Examples CallbackFilterIterator::__construct
