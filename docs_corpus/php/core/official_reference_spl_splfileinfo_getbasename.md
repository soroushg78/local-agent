## SplFileInfo::getBasename

Gets the base name of the file

```php
public stringSplFileInfo::getBasename stringsuffix""
```

This method returns the base name of the file, directory, or link without path info.

SplFileInfo::getBasename is locale aware, so for it to see the correct basename with multibyte character paths, the matching locale must be set using the setlocale function.

suffix Optional suffix to omit from the base name returned.

Returns the base name without path information.

SplFileInfo::getBasename example <?php $info = new SplFileInfo('file.txt'); var_dump($info->getBasename()); $info = new SplFileInfo('/path/to/file.txt'); var_dump($info->getBasename()); $info = new SplFileInfo('/path/to/file.txt'); var_dump($info->getBasename('.txt')); ?> string(8) "file.txt" string(8) "file.txt" string(4) "file"

SplFileInfo::getFilename
