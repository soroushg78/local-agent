## SplFileInfo::setInfoClass

Sets the class used with SplFileInfo::getFileInfo and SplFileInfo::getPathInfo

```php
public voidSplFileInfo::setInfoClass stringclassSplFileInfo::class
```

Use this method to set a custom class which will be used when SplFileInfo::getFileInfo and SplFileInfo::getPathInfo are called. The class name passed to this method must be SplFileInfo or a class derived from SplFileInfo.

class The class name to use when SplFileInfo::getFileInfo and SplFileInfo::getPathInfo are called.

SplFileInfo::setFileClass example <?php // Define a class which extends SplFileInfo class MyFoo extends SplFileInfo {} $info = new SplFileInfo('foo'); // Set the class name to use $info->setInfoClass('MyFoo'); var_dump($info->getFileInfo()); ?> object(MyFoo)#2 (0) { }

SplFileInfo::getFileInfo
