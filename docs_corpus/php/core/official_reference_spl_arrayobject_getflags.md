## ArrayObject::getFlags

Gets the behavior flags

```php
public intArrayObject::getFlags
```

Gets the behavior flags of the ArrayObject. See the ArrayObject::setFlags method for a list of the available flags.

Returns the behavior flags of the ArrayObject.

ArrayObject::getFlags example <?php // Array of available fruits $fruits = array("lemons" => 1, "oranges" => 4, "bananas" => 5, "apples" => 10); $fruitsArrayObject = new ArrayObject($fruits); // Get the current flags $flags = $fruitsArrayObject->getFlags(); var_dump($flags); // Set new flags $fruitsArrayObject->setFlags(ArrayObject::ARRAY_AS_PROPS); // Get the new flags $flags = $fruitsArrayObject->getFlags(); var_dump($flags); ?> int(0) int(2)

ArrayObject::setFlags
