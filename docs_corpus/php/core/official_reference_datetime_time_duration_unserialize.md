## Time\Duration::__unserialize

Restores a duration from serialized data

```php
public voidTime\Duration::__unserialize arraydata
```

Deserializes the `array` from the data parameter into a Time\Duration object. This method is called by unserialize and is not meant to be called directly.

- **data**: The serialized data as an array.

If data does not describe a valid duration, an Exception is thrown.
