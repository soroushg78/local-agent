## RecursiveArrayIterator::getChildren

Returns an iterator for the current entry if it is an array or an object

```php
public RecursiveArrayIteratornullRecursiveArrayIterator::getChildren
```

Returns an iterator for the current iterator entry.

An iterator for the current entry, if it is an array or object; or `null` on failure.

An InvalidArgumentException will be thrown if the current entry does not contain an array or an object.

RecursiveArrayIterator::getChildren example <?php $fruits = array("a" => "lemon", "b" => "orange", array("a" => "apple", "p" => "pear")); $iterator = new RecursiveArrayIterator($fruits); while ($iterator->valid()) { if ($iterator->hasChildren()) { // print all children foreach ($iterator->getChildren() as $key => $value) { echo $key . ' : ' . $value . "\n"; } } else { echo "No children.\n"; } $iterator->next(); } ?> No children. No children. a : apple p : pear

RecursiveArrayIterator::hasChildren
