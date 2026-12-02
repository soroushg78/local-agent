## SplFileInfo::getSize

Gets file size

```php
public intfalseSplFileInfo::getSize
```

Returns the filesize in bytes for the file referenced.

The filesize in bytes on success, or `false` on failure.

If the file is a symbolic link, the size of the target is returned. If the target does not exist, a RuntimeException is thrown. To obtain the size of the symbolic link itself, use the size element of the array returned by lstat.

A RuntimeException will be thrown if the file does not exist or an error occurs.

SplFileInfo::getSize example <?php $info = new SplFileInfo('example.jpg'); echo $info->getFilename() . " " . $info->getSize(); ?> example.jpg 15385

filesize lstat
