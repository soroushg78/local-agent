## SplFileObject::setMaxLineLen

Set maximum line length

```php
public voidSplFileObject::setMaxLineLen intmaxLength
```

Sets the maximum length of a line to be read.

maxLength The maximum length of a line.

Throws DomainException when maxLength is less than zero.

SplFileObject::setMaxLineLen example <?php $file = new SplFileObject("lipsum.txt"); $file->setMaxLineLen(20); foreach ($file as $line) { echo $line . "\n"; } ?> Contents of lipsum.txt Lorem ipsum dolor sit amet, consectetur adipiscing elit. Duis nec sapien felis, ac sodales nisl. Nulla vitae magna vitae purus aliquet consequat. Lorem ipsum dolor s it amet, consectetu r adipiscing elit. Duis nec sapien fel is, ac sodales nisl . Nulla vitae magna v itae purus aliquet consequat.

SplFileObject::getMaxLineLen
