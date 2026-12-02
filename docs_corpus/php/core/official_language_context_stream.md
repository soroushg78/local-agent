## Stream context options

Stream error handling context option listing

The options under the stream key are available for all wrappers. They control how the errors of stream operations that use the context are reported. See for an overview.

- **error_mode StreamErrorMode**: How errors are reported: as diagnostics such as E_WARNING (StreamErrorMode::Error), by throwing a StreamException for terminating errors (StreamErrorMode::Exception), or not at all (StreamErrorMode::Silent).

Defaults to StreamErrorMode::Error.

- **error_store StreamErrorStore**: Which errors are stored for retrieval with stream_last_errors.

Defaults to StreamErrorStore::Auto, which stores no errors with StreamErrorMode::Error, the non-terminating errors with StreamErrorMode::Exception, and all errors with StreamErrorMode::Silent.

- **error_handler callable**: A callback that is called once for every operation that reported errors, with the following signature:

```php
voidhandler arrayerrors
```

- **errors**: A list of StreamError objects with all errors of the operation, in the order in which they were reported.

The handler is called regardless of error_store, after the errors have been reported as diagnostics. It is not called if a StreamException is thrown. Its return value is ignored.

The values of these options are not validated when the context is created. If an operation reports an error and error_mode is not a StreamErrorMode, error_store is not a StreamErrorStore, or error_handler is not a valid callable, a TypeError is thrown.

These options cannot be set with stream_context_set_default, which throws a ValueError if these options are passed.

Only errors of the stream layer are affected. Other errors of a function, such as a ValueError or TypeError for an invalid argument, are thrown as usual.

### Throwing exceptions for stream errors

```php
<?php
$context = stream_context_create([
    'stream' => [
        'error_mode' => StreamErrorMode::Exception,
    ],
]);

try {
    $stream = fopen('/nonexistent/file.txt', 'r', false, $context);
} catch (StreamException $exception) {
    echo $exception->getMessage(), PHP_EOL;

    foreach ($exception->getErrors() as $error) {
        echo $error->wrapperName, ': ', $error->code->name, PHP_EOL;
    }
}

   
```

### Retrieving errors without diagnostics

```php
<?php
$context = stream_context_create([
    'stream' => [
        'error_mode' => StreamErrorMode::Silent,
    ],
]);

$stream = fopen('/nonexistent/file.txt', 'r', false, $context);
var_dump($stream);

foreach (stream_last_errors() as $error) {
    echo $error->code->name, ': ', $error->message, PHP_EOL;
}

   
```

### Receiving errors in an error handler

```php
<?php
$context = stream_context_create([
    'stream' => [
        'error_mode' => StreamErrorMode::Silent,
        'error_store' => StreamErrorStore::None,
        'error_handler' => function (array $errors): void {
            print_r($errors);
        },
    ],
]);

fopen('/nonexistent/file.txt', 'r', false, $context);

   
```
