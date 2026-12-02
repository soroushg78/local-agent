## DirectoryIterator::getExtension

Gets the file extension

```php
public stringDirectoryIterator::getExtension
```

Retrieves the file extension.

Returns a string containing the file extension, or an empty string if the file has no extension.

### DirectoryIterator::getExtension example

```php
<?php

$directory = new DirectoryIterator(__DIR__);
foreach ($directory as $fileinfo) {
    if ($fileinfo->isFile()) {
        echo $fileinfo->getExtension() . "\n";
    }
}

?>

   
```

Another way of getting the extension is to use the pathinfo function.

```php
<?php
$extension = pathinfo($fileinfo->getFilename(), PATHINFO_EXTENSION);
?>

    
```
