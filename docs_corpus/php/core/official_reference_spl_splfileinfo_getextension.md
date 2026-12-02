## SplFileInfo::getExtension

Gets the file extension

```php
public stringSplFileInfo::getExtension
```

Retrieves the file extension.

Returns a string containing the file extension, or an empty string if the file has no extension.

### SplFileInfo::getExtension example

```php
<?php

$info = new SplFileInfo('foo.txt');
var_dump($info->getExtension());

$info = new SplFileInfo('photo.jpg');
var_dump($info->getExtension());

$info = new SplFileInfo('something.tar.gz');
var_dump($info->getExtension());

?>

   
```

Another way of getting the extension is to use the pathinfo function.

```php
<?php
$extension = pathinfo($info->getFilename(), PATHINFO_EXTENSION);
?>

    
```
