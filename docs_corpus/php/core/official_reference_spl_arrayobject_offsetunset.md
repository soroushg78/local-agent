## ArrayObject::offsetUnset

Unsets the value at the specified index

```php
public voidArrayObject::offsetUnset mixedkey
```

Unsets the value at the specified index.

key The index being unset.

ArrayObject::offsetUnset example <?php $arrayobj = new ArrayObject(array(0=>'zero',2=>'two')); $arrayobj->offsetUnset(2); var_dump($arrayobj); ?> object(ArrayObject)#1 (1) { ["storage":"ArrayObject":private]=> array(1) { [0]=> string(4) "zero" } }
