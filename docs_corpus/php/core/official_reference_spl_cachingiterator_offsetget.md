## CachingIterator::offsetGet

Return an element from the cache

```php
public mixedCachingIterator::offsetGet stringkey
```

Returns the element stored under key in the cache. This method is called when the CachingIterator is read with array syntax, such as $iterator['key'].

The CachingIterator::FULL_CACHE flag must be set.

- **key**: The key of the element to retrieve.

Returns the cached element, or `null` if there is no element with the given key in the cache.

Throws a BadMethodCallException if the CachingIterator::FULL_CACHE flag is not set.

Emits an E_WARNING if there is no element with the given key in the cache.

### Accessing elements that have been iterated over

```php
<?php
$iterator = new CachingIterator(
    new ArrayIterator(['apple' => 3, 'banana' => 5, 'cherry' => 7]),
    CachingIterator::FULL_CACHE
);

foreach ($iterator as $fruit => $count) {
    if ($fruit === 'banana') {
        break;
    }
}

var_dump($iterator['apple']);
var_dump(isset($iterator['cherry']));
?>

   
```
