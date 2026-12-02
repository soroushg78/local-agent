## ArrayObject::count

Get the number of public properties in the ArrayObject

```php
public intArrayObject::count
```

Get the number of public properties in the ArrayObject.

The number of public properties in the ArrayObject.

When the ArrayObject is constructed from an array all properties are public.

ArrayObject::count example <?php class Example { public $public = 'prop:public'; private $prv = 'prop:private'; protected $prt = 'prop:protected'; } $arrayobj = new ArrayObject(new Example()); var_dump($arrayobj->count()); $arrayobj = new ArrayObject(array('first','second','third')); var_dump($arrayobj->count()); ?> int(1) int(3)
