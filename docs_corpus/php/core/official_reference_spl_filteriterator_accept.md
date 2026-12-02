## FilterIterator::accept

Check whether the current element of the iterator is acceptable

```php
public boolFilterIterator::accept
```

Returns whether the current element of the iterator is acceptable through this filter.

`true` if the current element is acceptable, otherwise `false`.

FilterIterator::accept example <?php // This iterator filters all values with less than 10 characters class LengthFilterIterator extends FilterIterator { public function accept() { // Only accept strings with a length of 10 and greater return strlen(parent::current()) >= 10; } } $arrayIterator = new ArrayIterator(array('test1', 'more than 10 characters')); $lengthFilter = new LengthFilterIterator($arrayIterator); foreach ($lengthFilter as $value) { echo $value . "\n"; } ?> more than 10 characters
