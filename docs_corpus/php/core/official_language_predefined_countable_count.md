## Countable::count

Count elements of an object

```php
public intCountable::count
```

This method is executed when the value for count is an object implementing Countable.

The custom count as an int.

### Countable::count example

```php
<?php

class Counter implements Countable
{
    private $count = 0;

    public function count(): int
    {
        return ++$this->count;
    }
}

$counter = new Counter;

for ($i = 0; $i < 10; ++$i) {
    echo "I have been count()ed " . count($counter) . " times\n";
}

?>

   
```
