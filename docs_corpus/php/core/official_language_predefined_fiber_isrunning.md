## Fiber::isRunning

Determines if the fiber is running

```php
public boolFiber::isRunning
```

Returns `true` only if the fiber is running. A fiber is considered running after a call to Fiber::start, Fiber::resume, or Fiber::throw that has not yet returned. Returns `false` if the fiber is not running.
