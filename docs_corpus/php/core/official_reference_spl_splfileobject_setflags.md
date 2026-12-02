## SplFileObject::setFlags

Sets flags for the SplFileObject

```php
public voidSplFileObject::setFlags intflags
```

Sets the flags to be used by the SplFileObject.

flags Bit mask of the flags to set. See SplFileObject constants for the available flags.

SplFileObject::setFlags example <?php $file = new SplFileObject("data.csv"); $file->setFlags(SplFileObject::READ_CSV); foreach ($file as $fields) { var_dump($fields); } ?>

SplFileObject::getFlags
