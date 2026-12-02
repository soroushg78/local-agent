## SplFileObject::getCsvControl

Get the delimiter, enclosure and escape character for CSV

```php
#[\Deprecated(since: '8.6')] public arraySplFileObject::getCsvControl
```

Gets the delimiter, enclosure and escape character used for parsing CSV fields.

Returns an indexed array containing the delimiter, enclosure and escape character.

8.6.0 This method has been deprecated. 7.4.0 The escape character can now be an empty string. 7.0.10 Added the escape character to the returned array.

SplFileObject::getCsvControl example <?php $file = new SplFileObject("data.txt"); print_r($file->getCsvControl()); ?> Array ( [0] => , [1] => " [2] => \ )
