## Generator::key

Get the yielded key

```php
public mixedGenerator::key
```

Gets the key of the yielded value.

Returns the yielded key.

Generator::key example <?php function Gen() { yield 'key' => 'value'; } $gen = Gen(); echo "{$gen->key()} => {$gen->current()}"; key => value
