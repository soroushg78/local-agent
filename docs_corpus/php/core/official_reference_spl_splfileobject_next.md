## SplFileObject::next

Read next line

```php
public voidSplFileObject::next
```

Moves ahead to the next line in the file.

SplFileObject::next example <?php // Read through file line by line $file = new SplFileObject("misc.txt"); while (!$file->eof()) { echo $file->current(); $file->next(); } ?>

SplFileObject::current SplFileObject::key SplFileObject::seek SplFileObject::rewind SplFileObject::valid
