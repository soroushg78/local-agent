## SplFileObject::eof

Reached end of file

```php
public boolSplFileObject::eof
```

Determine whether the end of file has been reached

Returns `true` if file is at EOF, `false` otherwise.

SplFileObject::eof example <?php $file = new SplFileObject("fruits.txt"); while ( ! $file->eof()) { echo $file->fgets(); } ?> apple banana cherry date elderberry

SplFileObject::valid feof
