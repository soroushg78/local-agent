## CallbackFilterIterator::__construct

Create a filtered iterator from another iterator

Creates a filtered iterator using the callback to determine which items are accepted or rejected.

- **iterator**: The iterator to be filtered.

- **callback**: The callback, which should return `true` to accept the current item or `false` otherwise. See Examples.

May be any valid callable value.

CallbackFilterIterator Examples CallbackFilterIterator::accept
