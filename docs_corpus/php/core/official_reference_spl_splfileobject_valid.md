## SplFileObject::valid

Not at EOF

```php
public boolSplFileObject::valid
```

Check whether EOF has been reached.

Returns `true` if not reached EOF, `false` otherwise.

SplFileObject::valid example <?php // Loop over a file, line by line $file = new SplFileObject("file.txt"); while ($file->valid()) { echo $file->fgets(); } ?>

SplFileObject::current SplFileObject::key SplFileObject::seek SplFileObject::next SplFileObject::rewind
