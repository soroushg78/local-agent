## array_key_exists

Checks if the given key or index exists in the array

```php
boolarray_key_exists stringintfloatboolresourcenullkey arrayarray
```

array_key_exists returns `true` if the given key is set in the array. key can be any value possible for an array index.

key Value to check. array An array with keys to check.

Returns `true` on success or `false` on failure.

array_key_exists will search for the keys in the first dimension only. Nested keys in multidimensional arrays will not be found.

array_key_exists example <?php $searchArray = ['first' => 1, 'second' => 4]; var_dump(array_key_exists('first', $searchArray)); ?> bool(true)

### array_key_exists vs isset

isset does not return `true` for array keys that correspond to a `null` value, while array_key_exists does.

```php
<?php
$searchArray = ['first' => null, 'second' => 4];

var_dump(isset($searchArray['first']));
var_dump(array_key_exists('first', $searchArray));
?>

   
```

isset array_keys in_array property_exists
