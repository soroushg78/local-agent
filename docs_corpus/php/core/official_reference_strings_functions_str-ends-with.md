## str_ends_with

Checks if a string ends with a given substring

```php
boolstr_ends_with stringhaystack stringneedle
```

Performs a case-sensitive check indicating if haystack ends with needle.

haystack The string to search in. needle The substring to search for in the haystack.

Returns `true` if haystack ends with needle, `false` otherwise.

Using the empty string '' <?php if (str_ends_with('abc', '')) { echo "All strings end with the empty string"; } ?> All strings end with the empty string Showing case-sensitivity <?php $string = 'The lazy fox jumped over the fence'; if (str_ends_with($string, 'fence')) { echo "The string ends with 'fence'\n"; } if (str_ends_with($string, 'Fence')) { echo 'The string ends with "Fence"'; } else { echo '"Fence" was not found because the case does not match'; } ?> The string ends with 'fence' "Fence" was not found because the case does not match

str_contains str_starts_with stripos strrpos strripos strstr strpbrk substr preg_match
