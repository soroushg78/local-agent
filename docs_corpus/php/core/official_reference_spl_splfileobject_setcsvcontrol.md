## SplFileObject::setCsvControl

Set the delimiter, enclosure and escape character for CSV

```php
#[\Deprecated(since: '8.6')] public voidSplFileObject::setCsvControl stringseparator"," stringenclosure"\"" stringescape"\\"
```

Sets the delimiter, enclosure and escape character for parsing CSV fields.

8.6.0 This method has been deprecated. 7.4.0 The escape parameter now also accepts an empty string to disable the proprietary escape mechanism.

SplFileObject::setCsvControl example <?php $file = new SplFileObject("data.csv"); $file->setFlags(SplFileObject::READ_CSV); $file->setCsvControl('|'); foreach ($file as $row) { list ($fruit, $quantity) = $row; // Do something with values } ?> Contents of data.csv <?php apples|20 bananas|14 cherries|87 ?>
