## Iterator::valid

Checks if current position is valid

```php
public boolIterator::valid
```

This method is called after Iterator::rewind and Iterator::next to check if the current position is valid.

The return value will be casted to bool and then evaluated. Returns `true` on success or `false` on failure.
