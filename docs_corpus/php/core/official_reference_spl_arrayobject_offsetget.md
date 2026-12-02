## ArrayObject::offsetGet

Returns the value at the specified index

```php
public mixedArrayObject::offsetGet mixedkey
```

key The index with the value.

The value at the specified index or `null`.

Produces an E_NOTICE error message when the specified index does not exist.

ArrayObject::offsetGet example <?php $arrayobj = new ArrayObject(array('zero', 7, 'example'=>'e.g.')); var_dump($arrayobj->offsetGet(1)); var_dump($arrayobj->offsetGet('example')); var_dump($arrayobj->offsetExists('notfound')); ?> int(7) string(4) "e.g." bool(false)
