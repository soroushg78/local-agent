## RegexIterator::accept

Get accept status

```php
public boolRegexIterator::accept
```

Matches (string) RegexIterator::current (or RegexIterator::key if the RegexIterator::USE_KEY flag is set) against the regular expression.

`true` if a match, `false` otherwise.

RegexIterator::accept example This example shows that only items matching the regular expression are accepted. <?php $names = new ArrayIterator(array('Ann', 'Bob', 'Charlie', 'David')); $filter = new RegexIterator($names, '/^[B-D]/'); foreach ($filter as $name) { echo $name . PHP_EOL; } ?> Bob Charlie David

RegexIterator constants RegexIterator::setFlags
