## RecursiveCachingIterator::__construct

Construct

Constructs a new RecursiveCachingIterator, which consists of a passed in iterator.

Whether the current element has children is checked when the iterator moves to it. If it does, its children are wrapped in a new RecursiveCachingIterator created with the same flags, which RecursiveCachingIterator::getChildren returns.

- **iterator**: The iterator being used. It must be a RecursiveIterator.

- **flags**: A bitmask of the CachingIterator constants, as for CachingIterator::__construct.

With CachingIterator::CATCH_GET_CHILD, an exception thrown by the RecursiveIterator::hasChildren or RecursiveIterator::getChildren method of the inner iterator is discarded, and the current element is treated as having no children.

Throws a TypeError if iterator is not a RecursiveIterator.

Throws a ValueError if flags contains more than one of CachingIterator::CALL_TOSTRING, CachingIterator::TOSTRING_USE_KEY, CachingIterator::TOSTRING_USE_CURRENT and CachingIterator::TOSTRING_USE_INNER.
