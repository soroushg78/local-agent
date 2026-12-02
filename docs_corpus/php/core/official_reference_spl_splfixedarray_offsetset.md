## SplFixedArray::offsetSet

Sets a new value at a specified index

```php
public voidSplFixedArray::offsetSet intindex mixedvalue
```

Sets the value at the specified index to value.

index The index being set. value The new value for the index.

Throws RuntimeException when index is outside the defined size of the array or when index cannot be parsed as an integer.
