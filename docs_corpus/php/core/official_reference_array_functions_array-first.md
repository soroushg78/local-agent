## array_first

Gets the first value of an array

```php
mixedarray_first arrayarray
```

Get the first value of the given array.

- **array**: An array.

Returns the first value of array if the array is not empty; `null` otherwise.

### Basic array_first Usage

```php
<?php
$array = [1 => 'a', 0 => 'b', 3 => 'c', 2 => 'd'];

$firstValue = array_first($array);

var_dump($firstValue);
?>

   
```
