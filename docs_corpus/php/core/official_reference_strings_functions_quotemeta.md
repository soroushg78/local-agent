## quotemeta

Quote meta characters

```php
stringquotemeta stringstring
```

Returns a version of str with a backslash character (\) before every character that is among these: . \ + * ? [ ^ ] ( $ )

string The input string.

Returns the string with meta characters quoted. If an empty string is given as string, an empty string is returned.

quotemeta example <?php var_dump(quotemeta('PHP is a popular scripting language. Fast, flexible, and pragmatic.')); ?> string(69) "PHP is a popular scripting language\. Fast, flexible, and pragmatic\."

addslashes addcslashes htmlentities htmlspecialchars nl2br stripslashes stripcslashes preg_quote
