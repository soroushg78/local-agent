## ArrayIterator::setFlags

Set behaviour flags

```php
#[\Deprecated(since: '8.6')] public voidArrayIterator::setFlags intflags
```

Set the flags that change the behavior of the ArrayIterator.

flags The new ArrayIterator behavior. It takes on either a bitmask, or named constants. Using named constants is strongly encouraged to ensure compatibility for future versions. The available behavior flags are listed below. The actual meanings of these flags are described in the predefined constants. ArrayIterator behavior flags value constant 1 ArrayIterator::STD_PROP_LIST 2 ArrayIterator::ARRAY_AS_PROPS

ArrayIterator::getFlags
