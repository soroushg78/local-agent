## FilterIterator::valid

Check whether the current element is valid

```php
public boolFilterIterator::valid
```

Checks whether the current element is valid.

The standard implementation of this function will initially return `false` until the inner iterator is advanced to the first accepted element.

`true` if the current element is valid, otherwise `false`
