## DirectoryIterator::seek

Seek to a DirectoryIterator item

```php
public voidDirectoryIterator::seek intoffset
```

Seek to a given position in the DirectoryIterator.

offset The zero-based numeric position to seek to.

DirectoryIterator::seek example Seek to the fourth item in the directory containing the script. The first two are usually . and .. <?php $iterator = new DirectoryIterator(dirname(__FILE__)); $iterator->seek(3); if ($iterator->valid()) { echo $iterator->getFilename(); } else { echo 'No file at position 3'; } ?>

DirectoryIterator::rewind DirectoryIterator::next SeekableIterator::seek
