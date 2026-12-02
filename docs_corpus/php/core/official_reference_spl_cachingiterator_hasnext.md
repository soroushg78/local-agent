## CachingIterator::hasNext

Check whether the inner iterator has a valid next element

```php
public boolCachingIterator::hasNext
```

Checks whether there is an element after the current one.

As the CachingIterator is one element ahead of its inner iterator, this checks whether the inner iterator is valid, which makes it possible to tell whether the current element is the last one before moving past it.

Returns `true` if there is an element after the current one, `false` otherwise.

### Detecting the last element

```php
<?php
$fruits = new CachingIterator(new ArrayIterator(['apple', 'banana', 'cherry']));

foreach ($fruits as $fruit) {
    echo $fruit;

    if ($fruits->hasNext()) {
        echo ', ';
    }
}
?>

   
```
