# The CachingIterator class

This object supports cached iteration over another iterator.

A CachingIterator is always one element ahead of its inner iterator: when it moves to an element, it stores the key and value of that element, and then moves the inner iterator forward. This makes it possible to know whether the current element is the last one, with CachingIterator::hasNext.

With the CachingIterator::FULL_CACHE flag, it also keeps every element that has been iterated over, which can then be accessed with array syntax or retrieved with CachingIterator::getCache.

- **CachingIterator::CALL_TOSTRING**: Convert every element to string.

- **CachingIterator::CATCH_GET_CHILD**: Don't throw exception in accessing children.

- **CachingIterator::TOSTRING_USE_KEY**: Use key for conversion to string.

- **CachingIterator::TOSTRING_USE_CURRENT**: Use current for conversion to string.

- **CachingIterator::TOSTRING_USE_INNER**: Use inner for conversion to string.

- **CachingIterator::FULL_CACHE**: Cache all read data.
