## MultipleIterator::valid

Checks the validity of sub iterators

```php
public boolMultipleIterator::valid
```

Checks the validity of the attached iterators. With MultipleIterator::MIT_NEED_ALL, all of them must be valid; with MultipleIterator::MIT_NEED_ANY, at least one of them must be valid.

Returns `true` if all attached iterators are valid (MultipleIterator::MIT_NEED_ALL) or at least one is valid (MultipleIterator::MIT_NEED_ANY), otherwise `false`. If no iterator is attached, `false` is returned.
