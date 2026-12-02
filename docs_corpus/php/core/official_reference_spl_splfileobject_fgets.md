## SplFileObject::fgets

Gets line from file

```php
public stringSplFileObject::fgets
```

Gets a line from the file.

Returns a string containing the next line from the file.

Throws a RuntimeException if the file cannot be read.

SplFileObject::fgets example This example simply outputs the contents of file.txt line-by-line. <?php $file = new SplFileObject("file.txt"); while (!$file->eof()) { echo $file->fgets(); } ?>

fgets SplFileObject::fgetss SplFileObject::fgetc SplFileObject::current
