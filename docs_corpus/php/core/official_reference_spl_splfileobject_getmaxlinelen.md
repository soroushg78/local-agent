## SplFileObject::getMaxLineLen

Get maximum line length

```php
public intSplFileObject::getMaxLineLen
```

Gets the maximum line length as set by SplFileObject::setMaxLineLen.

Returns the maximum line length if one has been set with SplFileObject::setMaxLineLen, default is 0.

SplFileObject::getMaxLineLen example <?php $file = new SplFileObject("file.txt"); var_dump($file->getMaxLineLen()); $file->setMaxLineLen(20); var_dump($file->getMaxLineLen()); ?> int(0) int(20)

SplFileObject::setMaxLineLen
