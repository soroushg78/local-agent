## SplFileInfo::openFile

Gets an SplFileObject object for the file

```php
public SplFileObjectSplFileInfo::openFile stringmode"r" booluseIncludePath`false` resourcenullcontext`null`
```

Creates an SplFileObject object of the file. This is useful because SplFileObject contains additional methods for manipulating the file whereas SplFileInfo is only useful for gaining information, like whether the file is writable.

mode The mode for opening the file. See the fopen documentation for descriptions of possible modes. The default is read only. useIncludePath context

The opened file as an SplFileObject object.

A RuntimeException if the file cannot be opened (e.g. insufficient access rights).

8.0.0 context is now nullable.

SplFileInfo::openFile example <?php $fileinfo = new SplFileInfo('/tmp/foo.txt'); if ($fileinfo->isWritable()) { $fileobj = $fileinfo->openFile('a'); $fileobj->fwrite("appended this sample text"); } ?>

SplFileObject stream_context_create fopen
