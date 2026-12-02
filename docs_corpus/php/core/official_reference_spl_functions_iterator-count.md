## iterator_count

Count the elements in an iterator

```php
intiterator_count Traversablearrayiterator
```

Count the elements in an iterator. iterator_count is not guaranteed to retain the current position of the iterator.

iterator The iterator being counted.

The number of elements in iterator.

iterator_count example <?php $iterator = new ArrayIterator(array('recipe'=>'pancakes', 'egg', 'milk', 'flour')); var_dump(iterator_count($iterator)); ?> int(4) iterator_count modifies position <?php $iterator = new ArrayIterator(['one', 'two', 'three']); var_dump($iterator->current()); var_dump(iterator_count($iterator)); var_dump($iterator->current()); ?> string(3) "one" int(3) NULL iterator_count in loops <?php $iterator = new ArrayIterator(['one', 'two', 'three']); foreach ($iterator as $key => $value) { echo "$key: $value (", iterator_count($iterator), ")\n"; }?> 0: one (3)
