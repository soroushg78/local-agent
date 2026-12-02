## SplFileObject::fread

Read from file

```php
public stringfalseSplFileObject::fread intlength
```

Reads the given number of bytes from the file.

- **length**: The number of bytes to read.

Returns the string read from the file .

SplFileObject::fread example <?php // Get contents of a file into a string $filename = "/usr/local/something.txt"; $file = new SplFileObject($filename, "r"); $contents = $file->fread($file->getSize()); ?>

Note that SplFileObject::fread reads from the current position of the file pointer. Use SplFileObject::ftell to find the current position of the pointer and SplFileObject::rewind (or SplFileObject::fseek) to rewind the pointer position.

fread
