## Iterator::rewind

Rewind the Iterator to the first element

```php
public voidIterator::rewind
```

Rewinds back to the first element of the Iterator.

This is the first method called when starting a loop. It will not be executed after loops.

As always calls this method before starting iteration, manually advancing the iterator position (for example via SplFileObject::seek) will be reset.

To iterate without rewinding the iterator, wrap it in a NoRewindIterator.

Any returned value is ignored.
