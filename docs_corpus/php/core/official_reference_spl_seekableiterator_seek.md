## SeekableIterator::seek

Seeks to a position

```php
public voidSeekableIterator::seek intoffset
```

Seeks to a given position in the iterator.

offset The position to seek to.

Implementations should throw an OutOfBoundsException if the offset is not seekable.

SeekableIterator::seek example Seek to the item at position 3 in the iterator (ArrayIterator implements SeekableIterator). <?php $array = array("apple", "banana", "cherry", "damson", "elderberry"); $iterator = new ArrayIterator($array); $iterator->seek(3); echo $iterator->current(); ?> damson

SeekableIterator Iterator
