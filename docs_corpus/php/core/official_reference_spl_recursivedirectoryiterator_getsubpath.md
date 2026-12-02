## RecursiveDirectoryIterator::getSubPath

Get sub path

```php
public stringRecursiveDirectoryIterator::getSubPath
```

Returns the sub path relative to the directory given in the constructor.

The sub path.

getSubPath example $directory = '/tmp'; $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory)); foreach ($it as $file) { echo 'SubPathName: ' . $it->getSubPathName() . "\n"; echo 'SubPath: ' . $it->getSubPath() . "\n\n"; } SubPathName: fruit/apple.xml SubPath: fruit SubPathName: stuff.xml SubPath: SubPathName: veggies/carrot.xml SubPath: veggies

RecursiveDirectoryIterator::getSubPathName RecursiveDirectoryIterator::key
