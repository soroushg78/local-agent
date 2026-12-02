## Generator::send

Send a value to the generator

```php
public mixedGenerator::send mixedvalue
```

Sends the given value to the generator as the result of the current expression and resumes execution of the generator.

If the generator is not at a expression when this method is called, it will first be let to advance to the first expression before sending the value. As such it is not necessary to "prime" PHP generators with a Generator::next call (like it is done in Python).

- **value**: Value to send into the generator. This value will be the return value of the expression the generator is currently at.

Returns the yielded value.

Using Generator::send to inject values <?php function printer() { echo "I'm printer!".PHP_EOL; while (true) { $string = yield; echo $string.PHP_EOL; } } $printer = printer(); $printer->send('Hello world!'); $printer->send('Bye world!'); ?> I'm printer! Hello world! Bye world!
