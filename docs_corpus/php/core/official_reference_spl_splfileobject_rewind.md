## SplFileObject::rewind

Rewind the file to the first line

```php
public voidSplFileObject::rewind
```

Rewinds the file back to the first line.

Throws a RuntimeException if cannot be rewound.

SplFileObject::rewind example <?php $file = new SplFileObject("misc.txt"); // Loop over whole file foreach ($file as $line) { } // Rewind to first line $file->rewind(); // Output first line echo $file->current(); ?>

SplFileObject::current SplFileObject::key SplFileObject::seek SplFileObject::next SplFileObject::valid
