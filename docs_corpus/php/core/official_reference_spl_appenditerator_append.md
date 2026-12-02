## AppendIterator::append

Appends an iterator

```php
public voidAppendIterator::append Iteratoriterator
```

Appends an iterator.

iterator The iterator to append.

AppendIterator::append example <?php $array_a = new ArrayIterator(array('a', 'b', 'c')); $array_b = new ArrayIterator(array('d', 'e', 'f')); $iterator = new AppendIterator; $iterator->append($array_a); $iterator->append($array_b); foreach ($iterator as $current) { echo $current; } ?> abcdef

AppendIterator::__construct
