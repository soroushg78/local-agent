## ArrayObject::offsetExists

Returns whether the requested index exists

```php
public boolArrayObject::offsetExists mixedkey
```

key The index being checked.

`true` if the requested index exists, otherwise `false`

ArrayObject::offsetExists example <?php $arrayobj = new ArrayObject(array('zero', 'one', 'example'=>'e.g.')); var_dump($arrayobj->offsetExists(1)); var_dump($arrayobj->offsetExists('example')); var_dump($arrayobj->offsetExists('notfound')); ?> bool(true) bool(true) bool(false)
