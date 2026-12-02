## SplFileObject::seek

Seek to specified line

```php
public voidSplFileObject::seek intline
```

Seek to specified line in the file.

line The zero-based line number to seek to.

Throws a LogicException if the line is negative.

SplFileObject::seek example This example outputs the third line of the script which is found at position 2. <?php $file = new SplFileObject(__FILE__); $file->seek(2); echo $file->current(); ?> $file->seek(2);

SplFileObject::current SplFileObject::key SplFileObject::next SplFileObject::rewind SplFileObject::valid
