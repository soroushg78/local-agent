## rsort

Sort an array in descending order

```php
truersort arrayarray intflagsSORT_REGULAR
```

Sorts array in place by values in descending order.

array The input array.

rsort example <?php $fruits = array("lemon", "orange", "banana", "apple"); rsort($fruits); foreach ($fruits as $key => $val) { echo "$key = $val\n"; } ?> 0 = orange 1 = lemon 2 = banana 3 = apple The fruits have been sorted in reverse alphabetical order.
