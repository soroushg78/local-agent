## json_last_error_msg

Returns the error string of the last json_validate(), json_encode() or json_decode() call

```php
stringjson_last_error_msg
```

Returns the error string of the last json_validate, json_encode or json_decode call, which did not specify JSON_THROW_ON_ERROR.

Returns the error message on success, or "No error" if no error has occurred.

json_last_error
