## RecursiveRegexIterator::hasChildren

Returns whether an iterator can be obtained for the current entry

```php
public boolRecursiveRegexIterator::hasChildren
```

Returns whether an iterator can be obtained for the current entry. This iterator can be obtained via RecursiveRegexIterator::getChildren.

Returns `true` if an iterator can be obtained for the current entry, otherwise returns `false`.

RecursiveRegexIterator::hasChildren example <?php $rArrayIterator = new RecursiveArrayIterator(array('test1', array('tet3', 'test4', 'test5'))); $rRegexIterator = new RecursiveRegexIterator($rArrayIterator, '/^test/', RecursiveRegexIterator::ALL_MATCHES); foreach ($rRegexIterator as $value) { var_dump($rRegexIterator->hasChildren()); } ?> bool(false) bool(true)

RecursiveRegexIterator::getChildren
