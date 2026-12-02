## UnitEnum::cases

Generates a list of cases on an enum

```php
public static arrayUnitEnum::cases
```

This method will return a packed array of all cases in an enumeration, in order of declaration.

An array of all defined cases of this enumeration, in order of declaration.

### Basic usage

The following example illustrates how enum cases are returned.

```php
<?php
enum Suit
{
    case Hearts;
    case Diamonds;
    case Clubs;
    case Spades;
}

var_dump(Suit::cases());

   
```
