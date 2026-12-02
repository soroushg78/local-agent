## RecursiveDirectoryIterator::getSubPathname

Get sub path and name

```php
public stringRecursiveDirectoryIterator::getSubPathname
```

Gets the sub path and filename.

The sub path (sub directory) and filename.

getSubPathname example $directory = '/tmp'; $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory)); foreach ($it as $file) { echo 'SubPathName: ' . $it->getSubPathname() . "\n"; echo 'SubPath: ' . $it->getSubPath() . "\n\n"; } SubPathName: fruit/apple.xml SubPath: fruit SubPathName: stuff.xml SubPath: SubPathName: veggies/carrot.xml SubPath: veggies

RecursiveDirectoryIterator::getSubPath RecursiveDirectoryIterator::key
