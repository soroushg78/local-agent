## SplFileObject::fwrite

Write to file

```php
public intfalseSplFileObject::fwrite stringdata intnulllength`null`
```

Writes the contents of data to the file

data The string to be written to the file. length If the length argument is int, writing will stop after length bytes have been written or the end of data is reached, whichever comes first.

Returns the number of bytes written, or `false` on error.

SplFileObject::fwrite example <?php $file = new SplFileObject("fwrite.txt", "w"); $written = $file->fwrite("12345"); echo "Wrote $written bytes to file"; ?> Wrote 5 bytes to file

fwrite
