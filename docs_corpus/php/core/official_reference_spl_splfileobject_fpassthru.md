## SplFileObject::fpassthru

Output all remaining data on a file pointer

```php
public intSplFileObject::fpassthru
```

Reads to EOF on the given file pointer from the current position and writes the results to the output buffer.

You may need to call SplFileObject::rewind to reset the file pointer to the beginning of the file if you have already written data to the file.

Returns the number of characters read from handle and passed through to the output.

SplFileObject::fpassthru example <?php // Open the file in binary mode $file = new SplFileObject("./img/ok.png", "rb"); // Send the right headers header("Content-Type: image/png"); header("Content-Length: " . $file->getSize()); // Dump the picture and end script $file->fpassthru(); exit; ?>

fpassthru
