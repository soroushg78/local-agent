## ksort

Sort an array by key in ascending order

```php
trueksort arrayarray intflagsSORT_REGULAR
```

Sorts array in place by keys in ascending order.

array The input array.

8.2.0 This function now does numeric string comparison under SORT_REGULAR using the standard PHP 8 rules.

ksort example <?php $fruits = array("d"=>"lemon", "a"=>"orange", "b"=>"banana", "c"=>"apple"); ksort($fruits); foreach ($fruits as $key => $val) { echo "$key = $val\n"; } ?> a = orange b = banana c = apple d = lemon

ksort with int keys <?php $a = [0 => 'First', 2 => 'Last', 1 => 'Middle']; var_dump($a); ksort($a); var_dump($a); ?> array(3) { [0]=> string(5) "First" [2]=> string(4) "Last" [1]=> string(6) "Middle" } array(3) { [0]=> string(5) "First" [1]=> string(6) "Middle" [2]=> string(4) "Last" }
