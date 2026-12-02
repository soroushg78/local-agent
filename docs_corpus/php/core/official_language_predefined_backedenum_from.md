## BackedEnum::from

Maps a scalar to an enum instance

```php
public static staticBackedEnum::from intstringvalue
```

The from method translates a string or int into the corresponding Enum case, if any. If there is no matching case defined, it will throw a ValueError.

- **value**: The scalar value to map to an enum case.

A case instance of this enumeration.

### Basic usage

The following example illustrates how enum cases are returned.

```php
<?php
enum Suit: string
{
    case Hearts = 'H';
    case Diamonds = 'D';
    case Clubs = 'C';
    case Spades = 'S';
}

$h = Suit::from('H');

var_dump($h);

$b = Suit::from('B');
?>

   
```

UnitEnum::cases BackedEnum::tryFrom
