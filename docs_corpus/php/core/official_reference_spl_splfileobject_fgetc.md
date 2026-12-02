## SplFileObject::fgetc

Gets character from file

```php
public stringfalseSplFileObject::fgetc
```

Gets a character from the file.

Returns a string containing a single character read from the file or `false` on EOF.

SplFileObject::fgetc example <?php $file = new SplFileObject('file.txt'); while (false !== ($char = $file->fgetc())) { echo "$char\n"; } ?>

SplFileObject::fgets
