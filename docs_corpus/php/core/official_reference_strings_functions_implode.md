## implode

Join array elements with a string

```php
stringimplode stringseparator arrayarray
```

Alternative signature (not supported with named arguments):

```php
stringimplode arrayarray
```

Legacy signature (deprecated as of PHP 7.4.0, removed as of PHP 8.0.0):

```php
stringimplode arrayarray stringseparator
```

Join array elements with a separator string.

separator Optional. Defaults to an empty string. array The array of strings to implode.

Returns a string containing a string representation of all the array elements in the same order, with the separator string between each element.

implode example <?php $array = ['lastname', 'email', 'phone']; var_dump(implode(",", $array)); // string(20) "lastname,email,phone" // Empty string when using an empty array: var_dump(implode('hello', [])); // string(0) "" // The separator is optional: var_dump(implode(['a', 'b', 'c'])); // string(3) "abc" ?>

explode preg_split http_build_query
