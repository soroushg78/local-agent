## ArrayObject::getIteratorClass

Gets the iterator classname for the ArrayObject

```php
public stringArrayObject::getIteratorClass
```

Gets the class name of the array iterator that is used by ArrayObject::getIterator().

Returns the iterator class name that is used to iterate over this object.

ArrayObject::getIteratorClass example <?php // Custom ArrayIterator (inherits from ArrayIterator) class MyArrayIterator extends ArrayIterator { // custom implementation } // Array of available fruits $fruits = array("lemons" => 1, "oranges" => 4, "bananas" => 5, "apples" => 10); $fruitsArrayObject = new ArrayObject($fruits); // Get the current class name $className = $fruitsArrayObject->getIteratorClass(); var_dump($className); // Set new classname $fruitsArrayObject->setIteratorClass('MyArrayIterator'); // Get the new iterator classname $className = $fruitsArrayObject->getIteratorClass(); var_dump($className); ?> string(13) "ArrayIterator" string(15) "MyArrayIterator"

The ArrayObject::setIteratorClass method
