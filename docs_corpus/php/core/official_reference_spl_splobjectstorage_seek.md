## SplObjectStorage::seek

Seeks iterator to a position

```php
public voidSplObjectStorage::seek intoffset
```

Seeks to a given position in the iterator.

- **offset**: The position to seek to.

Throws an OutOfBoundsException if the offset is not seekable.

### SplObjectStorage::seek example

Seeks to item position 2 in the iterator.

```php
<?php
class Test {
    public function __construct(public string $marker) {}
}

$a = new Test("a");
$b = new Test("b");
$c = new Test("c");

$storage = new SplObjectStorage();
$storage[$a] = "first";
$storage[$b] = "second";
$storage[$c] = "third";

$storage->seek(2);
var_dump($storage->key());
var_dump($storage->current());
?>

   
```
