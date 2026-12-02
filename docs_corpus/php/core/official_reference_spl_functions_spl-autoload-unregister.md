## spl_autoload_unregister

Unregister given function as __autoload() implementation

```php
boolspl_autoload_unregister callablecallback
```

Removes a function from the autoload queue. If the queue is activated and empty after removing the given function then it will be deactivated.

When this function results in the queue being deactivated, any __autoload function that previously existed will not be reactivated.

callback The autoload function being unregistered.

Returns `true` on success or `false` on failure.
