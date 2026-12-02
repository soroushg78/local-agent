## prev

Rewind the internal array pointer

```php
mixedprev arrayobjectarray
```

Rewind the internal array pointer.

prev behaves just like next, except it rewinds the internal array pointer one place instead of advancing it.

array The input array.

Returns the array value in the previous place that's pointed to by the internal array pointer, or `false` if there are no more elements.

Once the internal array pointer has moved before the first element, it stays there until the array is modified: next cannot move it back. Use reset or end to reposition it.

Example use of prev and friends <?php $transport = array('foot', 'bike', 'car', 'plane'); echo $mode = current($transport), PHP_EOL; // $mode = 'foot'; echo $mode = next($transport), PHP_EOL; // $mode = 'bike'; echo $mode = next($transport), PHP_EOL; // $mode = 'car'; echo $mode = prev($transport), PHP_EOL; // $mode = 'bike'; echo $mode = end($transport), PHP_EOL; // $mode = 'plane'; ?>

The beginning of an array is indistinguishable from a bool `false` element. To make the distinction, check that the key of the prev element is not `null`.

current end next reset each
