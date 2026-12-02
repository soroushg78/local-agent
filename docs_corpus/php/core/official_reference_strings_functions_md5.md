## md5

Calculate the md5 hash of a string

```php
stringmd5 stringstring boolbinary`false`
```

Calculates the MD5 hash of string using the RSA Data Security, Inc. MD5 Message-Digest Algorithm, and returns that hash.

string The string. binary If the optional binary is set to `true`, then the md5 digest is instead returned in raw binary format with a length of 16.

Returns the hash as a 32-character hexadecimal number.

A md5 example <?php $str = 'apple'; if (md5($str) === '1f3870be274f6c49b3e31a0c6728957f') { echo "Would you like a green or red apple?"; } ?>

hash password_hash
