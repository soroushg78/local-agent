# The ArrayIterator class

Allows the removal of elements, and the modification of keys or values while iterating over arrays or objects.

To iterate the same array more than once, it is recommended to instantiate ArrayObject and use the ArrayIterator instance either implicitly created when using to iterate over the array stored internally, or create one by calling the ArrayObject::getIterator method manually.

# ArrayIterator Flags

- **ArrayIterator::STD_PROP_LIST**: Properties of the object have their normal functionality when accessed as list (var_dump, , etc.).

- **ArrayIterator::ARRAY_AS_PROPS**: Entries can be accessed as properties (read and write).
