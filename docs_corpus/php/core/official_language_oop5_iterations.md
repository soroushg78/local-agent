## Object Iteration

PHP provides a way for objects to be defined so it is possible to iterate through a list of items with, for example, a statement. By default, all visible properties will be used for the iteration.

## Simple Object Iteration

```php
<?php
class MyClass
{
    public $var1 = 'value 1';
    public $var2 = 'value 2';
    public $var3 = 'value 3';

    protected $protected = 'protected var';
    private   $private   = 'private var';

    function iterateVisible() {
       echo "MyClass::iterateVisible:\n";
       foreach ($this as $key => $value) {
           print "$key => $value\n";
       }
    }
}

$class = new MyClass();

foreach($class as $key => $value) {
    print "$key => $value\n";
}
echo "\n";

$class->iterateVisible();

?>

   
```

As the output shows, the iterated through all of the visible properties that could be accessed.

Generators Iterator IteratorAggregate SPL Iterators
