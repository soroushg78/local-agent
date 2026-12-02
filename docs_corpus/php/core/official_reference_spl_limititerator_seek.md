## LimitIterator::seek

Seek to the given position

```php
public intLimitIterator::seek intoffset
```

Moves the iterator to the offset specified by offset.

offset The position to seek to.

Returns the offset position after seeking.

Throws an OutOfBoundsException if the position is outside of the limits specified in LimitIterator::__construct.

LimitIterator::current LimitIterator::key LimitIterator::rewind LimitIterator::next LimitIterator::valid
