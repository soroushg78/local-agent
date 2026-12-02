## hex2bin

Decodes a hexadecimally encoded binary string

```php
stringfalsehex2bin stringstring
```

Decodes a hexadecimally encoded binary string.

This function does NOT convert a hexadecimal number to a binary number. This can be done using the base_convert function.

- **string**: Hexadecimal representation of data.

Returns the binary representation of the given data .

If the hexadecimal input string is of odd length or invalid hexadecimal string an E_WARNING level error is thrown.

### hex2bin example

```php
<?php
$hex = hex2bin("6578616d706c65206865782064617461");
var_dump($hex);
?>

   
```

bin2hex unpack
