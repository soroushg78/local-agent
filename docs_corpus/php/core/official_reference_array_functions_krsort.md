## krsort

Sort an array by key in descending order

```php
truekrsort arrayarray intflagsSORT_REGULAR
```

Sorts array in place by keys in descending order.

array The input array.

8.2.0 This function now does numeric string comparison under SORT_REGULAR using the standard PHP 8 rules.

krsort example <?php $fruits = array("d"=>"lemon", "a"=>"orange", "b"=>"banana", "c"=>"apple"); krsort($fruits); foreach ($fruits as $key => $val) { echo "$key = $val\n"; } ?> d = lemon c = apple b = banana a = orange
