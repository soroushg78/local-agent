## shuffle

Shuffle an array

```php
trueshuffle arrayarray
```

This function shuffles (randomizes the order of the elements in) an array.

array The array.

7.1.0 The internal randomization algorithm has been changed to use the Mersenne Twister Random Number Generator instead of the libc rand function.

shuffle example <?php $numbers = range(1, 20); shuffle($numbers); foreach ($numbers as $number) { echo "$number "; } ?>

Random\Randomizer::shuffleArray Random\Randomizer::shuffleBytes Random\Randomizer::pickArrayKeys
