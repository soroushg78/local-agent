## convert_uuencode

Uuencode a string

```php
stringconvert_uuencode stringstring
```

convert_uuencode encodes a string using the uuencode algorithm.

Uuencode translates all strings (including binary data) into printable characters, making them safe for network transmissions. Uuencoded data is about 35% larger than the original.

convert_uuencode neither produces the begin nor the end line, which are part of uuencoded files.

string The data to be encoded.

Returns the uuencoded data.

convert_uuencode example <?php $some_string = "test\ntext text\r\n"; echo convert_uuencode($some_string); ?> 0=&5S=`IT97AT('1E>'0-"@`` `

convert_uudecode base64_encode
