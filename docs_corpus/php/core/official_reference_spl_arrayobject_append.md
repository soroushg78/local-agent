## ArrayObject::append

Appends the value

```php
public voidArrayObject::append mixedvalue
```

Appends a new value as the last element.

This method cannot be called when the ArrayObject was constructed from an object. Use ArrayObject::offsetSet instead.

value The value being appended.

ArrayObject::append example <?php $arrayobj = new ArrayObject(array('first','second','third')); $arrayobj->append('fourth'); $arrayobj->append(array('five', 'six')); var_dump($arrayobj); ?> object(ArrayObject)#1 (1) { ["storage":"ArrayObject":private]=> array(5) { [0]=> string(5) "first" [1]=> string(6) "second" [2]=> string(5) "third" [3]=> string(6) "fourth" [4]=> array(2) { [0]=> string(4) "five" [1]=> string(3) "six" } } }

ArrayObject::offsetSet
