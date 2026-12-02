## LimitIterator::getPosition

Return the current position

```php
public intLimitIterator::getPosition
```

Gets the current zero-based position of the inner Iterator.

The current position.

LimitIterator::getPosition example <?php $fruits = array( 'a' => 'apple', 'b' => 'banana', 'c' => 'cherry', 'd' => 'damson', 'e' => 'elderberry' ); $array_it = new ArrayIterator($fruits); $limit_it = new LimitIterator($array_it, 2, 3); foreach ($limit_it as $item) { echo $limit_it->getPosition() . ' ' . $item . "\n"; } ?> 2 cherry 3 damson 4 elderberry

FilterIterator::key
