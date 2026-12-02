## str_shuffle

Randomly shuffles a string

```php
stringstr_shuffle stringstring
```

str_shuffle shuffles a string. One permutation of all possible is created.

string The input string.

Returns the shuffled string.

7.1.0 The internal randomization algorithm has been changed to use the Mersenne Twister Random Number Generator instead of the libc rand function.

str_shuffle example <?php $str = 'abcdef'; $shuffled = str_shuffle($str); // This will echo something like: bfdaec echo $shuffled; ?>

Random\Randomizer::shuffleBytes Random\Randomizer::shuffleArray
