## ArrayObject::ksort

Sort the entries by key

```php
public trueArrayObject::ksort intflagsSORT_REGULAR
```

Sorts the entries by key, maintaining key to entry correlations. This is useful mainly for associative arrays.

ArrayObject::ksort example <?php $fruits = array("d" => "lemon", "a" => "orange", "b" => "banana", "c" => "apple"); $fruitArrayObject = new ArrayObject($fruits); $fruitArrayObject->ksort(); foreach ($fruitArrayObject as $key => $val) { echo "$key = $val\n"; } ?> a = orange b = banana c = apple d = lemon

ArrayObject::asort ArrayObject::natsort ArrayObject::natcasesort ArrayObject::uasort ArrayObject::uksort ksort
