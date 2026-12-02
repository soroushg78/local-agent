## DateTimeImmutable::getLastErrors

Returns the warnings and errors

```php
public static arrayfalseDateTimeImmutable::getLastErrors
```

Returns an array of warnings and errors found while parsing a date/time string.

Returns array containing info about warnings and errors, or `false` if there are neither warnings nor errors.

8.2.0 Before PHP 8.2.0, this function did not return `false` when there were no warnings or errors. Instead, it would always return the documented array structure.

### DateTimeImmutable::getLastErrors example

```php
<?php
try {
    $date = new DateTimeImmutable('asdfasdf');
} catch (Exception $e) {
    // For demonstration purposes only...
    print_r(DateTimeImmutable::getLastErrors());

    // The real object-oriented way to do this is
    echo $e->getMessage();
}
?>

   
```

The indexes 6, and 0 in the example output refer to the character index in the string where the error occurred.

### Detecting rolled over dates

```php
<?php
$date = DateTimeImmutable::createFromFormat('!Y-m-d', '2020-02-30');
print_r(DateTimeImmutable::getLastErrors());

   
```
