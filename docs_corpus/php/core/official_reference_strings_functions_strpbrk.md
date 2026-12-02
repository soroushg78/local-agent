## strpbrk

Search a string for any of a set of characters

```php
stringfalsestrpbrk stringstring stringcharacters
```

strpbrk searches the string string for any of the characters in characters.

string The string where characters is looked for. characters This parameter is case sensitive.

Returns a string starting from the character found, or `false` if it is not found.

Throws a ValueError if characters is empty.

strpbrk example <?php $text = 'This is a Simple text.'; // this echoes "is is a Simple text." because 'i' is matched first echo strpbrk($text, 'mi'), PHP_EOL; // this echoes "Simple text." because chars are case sensitive echo strpbrk($text, 'S'), PHP_EOL; ?>

strpos strstr preg_match
