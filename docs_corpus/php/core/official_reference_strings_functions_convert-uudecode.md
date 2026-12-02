## convert_uudecode

Decode a uuencoded string

```php
stringfalseconvert_uudecode stringstring
```

convert_uudecode decodes a uuencoded string.

convert_uudecode neither accepts the begin nor the end line, which are part of uuencoded files.

string The uuencoded data.

Returns the decoded data as a string .

convert_uudecode example <?php echo convert_uudecode("+22!L;W9E(%!(4\"$`\n`"); ?> I love PHP!

convert_uuencode
