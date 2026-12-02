## chunk_split

Split a string into smaller chunks

```php
stringchunk_split stringstring intlength76 stringseparator"\r\n"
```

Can be used to split a string into smaller chunks which is useful for e.g. converting base64_encode output to match RFC 2045 semantics. It inserts separator every length characters.

string The string to be chunked. length The chunk length. separator The line ending sequence.

Returns the chunked string.

Throws a ValueError if length is less than 1.

chunk_split example <?php $data = 'This is quite a long string, which will get broken up because the line is going to be too long after base64 encoding it.'; // format $data using RFC 2045 semantics $new_string = chunk_split(base64_encode($data)); echo $new_string, PHP_EOL; ?>

str_split explode wordwrap RFC 2045
