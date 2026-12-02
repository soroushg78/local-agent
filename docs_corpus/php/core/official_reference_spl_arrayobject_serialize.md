## ArrayObject::serialize

Serialize an ArrayObject

```php
public stringArrayObject::serialize
```

Serializes an ArrayObject.

The serialized representation of the ArrayObject.

ArrayObject::serialize example <?php $o = new ArrayObject(); $s1 = serialize($o); $s2 = $o->serialize(); var_dump($s1); var_dump($s2); ?> string(45) "C:11:"ArrayObject":21:{x:i:0;a:0:{};m:a:0:{}}" string(21) "x:i:0;a:0:{};m:a:0:{}"

ArrayObject::unserialize serialize Serializing Objects
