## SplFileInfo::getFilename

Gets the filename

```php
public stringSplFileInfo::getFilename
```

Gets the filename without any path information.

The filename.

SplFileInfo::getFilename example <?php $info = new SplFileInfo('foo.txt'); var_dump($info->getFilename()); $info = new SplFileInfo('/path/to/foo.txt'); var_dump($info->getFilename()); $info = new SplFileInfo('http://www.php.net/'); var_dump($info->getFilename()); $info = new SplFileInfo('http://www.php.net/svn.php'); var_dump($info->getFilename()); ?> string(7) "foo.txt" string(7) "foo.txt" string(11) "www.php.net" string(7) "svn.php"

SplFileInfo::getBasename
