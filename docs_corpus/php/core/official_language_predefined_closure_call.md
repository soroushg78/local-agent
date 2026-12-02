## Closure::call

Binds and calls the closure

```php
public mixedClosure::call objectnewThis mixedargs
```

Temporarily binds the closure to newThis, and calls it with any given parameters.

- **newThis**: The object to bind the closure to for the duration of the call.

- **args**: Zero or more parameters, which will be given as parameters to the closure.

Returns the return value of the closure.

### Closure::call example

```php
<?php
class Value {
    protected $value;

    public function __construct($value) {
        $this->value = $value;
    }

    public function getValue() {
        return $this->value;
    }
}

$three = new Value(3);
$four = new Value(4);

$closure = function ($delta) { var_dump($this->getValue() + $delta); };
$closure->call($three, 4);
$closure->call($four, 4);
?>

   
```
