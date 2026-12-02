## SplFileObject::getFlags

Gets flags for the SplFileObject

```php
public intSplFileObject::getFlags
```

Gets the flags set for an instance of SplFileObject as an int.

Returns an int representing the flags.

SplFileObject::getFlags example <?php $file = new SplFileObject(__FILE__, "r"); if ($file->getFlags() & SplFileObject::SKIP_EMPTY) { echo "Skipping empty lines\n"; } else { echo "Not skipping empty lines\n"; } $file->setFlags(SplFileObject::SKIP_EMPTY); if ($file->getFlags() & SplFileObject::SKIP_EMPTY) { echo "Skipping empty lines\n"; } else { echo "Not skipping empty lines\n"; } ?> Not skipping empty lines Skipping empty lines

SplFileObject::setFlags
