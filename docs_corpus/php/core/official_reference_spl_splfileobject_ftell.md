## SplFileObject::ftell

Return current file position

```php
public intfalseSplFileObject::ftell
```

Returns the position of the file pointer which represents the current offset in the file stream.

Returns the position of the file pointer as an integer, or `false` on error.

SplFileObject::ftell example <?php $file = new SplFileObject("/etc/passwd"); // Read first line $data = $file->fgets(); // Where are we? echo $file->ftell(); ?>

ftell
