## MultipleIterator::key

Gets the keys of the attached iterators

```php
public arrayMultipleIterator::key
```

Gets the current keys of all attached iterators, by calling Iterator::key on each valid one.

With MultipleIterator::MIT_KEYS_NUMERIC, the keys are listed in the order in which the iterators were attached. With MultipleIterator::MIT_KEYS_ASSOC, they are keyed by the information associated with each iterator by MultipleIterator::attachIterator.

An array containing the current keys of each attached iterator. With MultipleIterator::MIT_NEED_ANY, `null` is used for the iterators that are not valid.

Throws a RuntimeException if no iterator is attached, or if MultipleIterator::MIT_NEED_ALL is set and at least one attached iterator is not valid.

Throws an InvalidArgumentException if MultipleIterator::MIT_KEYS_ASSOC is set and an iterator was attached without associated information.

### MultipleIterator::key example

```php
<?php
$iterator = new MultipleIterator(MultipleIterator::MIT_NEED_ANY | MultipleIterator::MIT_KEYS_ASSOC);
$iterator->attachIterator(new ArrayIterator(['a' => 'apple', 'b' => 'banana']), 'fruit');
$iterator->attachIterator(new ArrayIterator(['x' => 'red']), 'color');

$iterator->rewind();
while ($iterator->valid()) {
    var_dump($iterator->key());
    $iterator->next();
}
?>

   
```
