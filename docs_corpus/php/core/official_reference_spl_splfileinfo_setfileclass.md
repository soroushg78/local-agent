## SplFileInfo::setFileClass

Sets the class used with SplFileInfo::openFile

```php
public voidSplFileInfo::setFileClass stringclassSplFileObject::class
```

Use this method to set a custom class which will be used when SplFileInfo::openFile is called. The class name passed to this method must be SplFileObject or a class derived from SplFileObject.

class The class name to use when SplFileInfo::openFile is called.

SplFileInfo::setFileClass example <?php // Create a class extending SplFileObject class MyFoo extends SplFileObject {} $info = new SplFileInfo(__FILE__); // Set the class to use $info->setFileClass('MyFoo'); var_dump($info->openFile()); ?> object(MyFoo)#2 (0) { }

SplFileInfo::openFile
