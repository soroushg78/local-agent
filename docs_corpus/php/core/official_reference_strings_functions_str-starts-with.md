## str_starts_with

Checks if a string starts with a given substring

```php
boolstr_starts_with stringhaystack stringneedle
```

Performs a case-sensitive check indicating if haystack begins with needle.

haystack The string to search in. needle The substring to search for in the haystack.

Returns `true` if haystack begins with needle, `false` otherwise.

Using the empty string '' <?php if (str_starts_with('abc', '')) { echo "All strings start with the empty string"; } ?> All strings start with the empty string Showing case-sensitivity <?php $string = 'The lazy fox jumped over the fence'; if (str_starts_with($string, 'The')) { echo "The string starts with 'The'\n"; } if (str_starts_with($string, 'the')) { echo 'The string starts with "the"'; } else { echo '"the" was not found because the case does not match'; } ?> The string starts with 'The' "the" was not found because the case does not match

str_contains str_ends_with stripos strrpos strripos strstr strpbrk substr preg_match
