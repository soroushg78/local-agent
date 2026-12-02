## quoted_printable_encode

Convert a 8 bit string to a quoted-printable string

```php
stringquoted_printable_encode stringstring
```

Returns a quoted printable string created according to RFC2045, section 6.7.

This function is similar to imap_8bit, except this one does not require the IMAP module to work.

string The input string.

Returns the encoded string.

quoted_printable_encode example <?php $encoded = quoted_printable_encode('Möchten Sie ein paar Äpfel?'); var_dump($encoded); var_dump(quoted_printable_decode($encoded)); ?> string(37) "M=C3=B6chten Sie ein paar =C3=84pfel?" string(29) "Möchten Sie ein paar Äpfel?"

quoted_printable_decode iconv_mime_encode
