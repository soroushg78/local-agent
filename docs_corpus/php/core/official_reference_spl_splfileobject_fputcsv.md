## SplFileObject::fputcsv

Write a field array as a CSV line

```php
#[\Deprecated(since: '8.6')] public intfalseSplFileObject::fputcsv arrayfields stringseparator"," stringenclosure"\"" stringescape"\\" stringeol"\n"
```

Writes the fields array to the file as a CSV line.

- **fields**: An array of values.

- **eol**: The optional eol parameter sets a custom End of Line sequence.

If an enclosure character is contained in a field, it will be escaped by doubling it, unless it is immediately preceded by an escape.

Returns the length of the written string.

8.6.0 This method has been deprecated. 8.1.0 The optional eol parameter has been added. 7.4.0 The escape parameter now also accepts an empty string to disable the proprietary escape mechanism.

SplFileObject::fputcsv example <?php $list = array ( array('aaa', 'bbb', 'ccc', 'dddd'), array('123', '456', '789'), array('"aaa"', '"bbb"') ); $file = new SplFileObject('file.csv', 'w'); foreach ($list as $fields) { $file->fputcsv($fields, ',', '"', ''); } ?> The above example will write the following to file.csv: aaa,bbb,ccc,dddd 123,456,789 """aaa""","""bbb"""
