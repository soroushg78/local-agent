## array_last

Gets the last value of an array

```php
mixedarray_last arrayarray
```

Get the last value of the given array.

- **array**: An array.

Returns the last value of array if the array is not empty; `null` otherwise.

### Basic array_last Usage

```php
<?php
$array = [1 => 'a', 0 => 'b', 3 => 'c', 2 => 'd'];

$lastValue = array_last($array);

var_dump($lastValue);
?>

   
```
