## SplFileInfo::isWritable

Tells if the entry is writable

```php
public boolSplFileInfo::isWritable
```

Checks if the current entry is writable.

Returns `true` if writable, `false` otherwise;

SplFileInfo::isWritable example <?php $info = new SplFileInfo('locked.jpg'); if (!$info->isWritable()) { echo $info->getFilename() . ' is not writable'; } ?> locked.jpg is not writable
