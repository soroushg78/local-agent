# PHP Concurrency, Attributes, SPL & Error Handling

## Exceptions, Error Hierarchy & Safe Resource Cleanup
PHP separates `Error` (engine errors like `TypeError`, `ValueError`) and `Exception` under the `Throwable` interface. Always catch specific exceptions first and use `finally` for deterministic cleanup.

```php
<?php

declare(strict_types=1);

final class GatewayTimeoutException extends RuntimeException {}

function fetchWithCleanup(string $path): string
{
    $handle = fopen($path, 'rb');
    if ($handle === false) {
        throw new RuntimeException("Unable to open {$path}");
    }

    try {
        $data = stream_get_contents($handle);
        if ($data === false) {
            throw new GatewayTimeoutException('Failed reading stream.');
        }
        return $data;
    } finally {
        fclose($handle);
    }
}
```

## Native Attributes (`#[Attribute]`)
Attributes attach structured metadata to classes, methods, properties, and parameters without parsing docblocks.

```php
<?php

declare(strict_types=1);

#[Attribute(Attribute::TARGET_METHOD | Attribute::IS_REPEATABLE)]
final readonly class Route
{
    public function __construct(
        public string $method,
        public string $path,
    ) {}
}

final class InvoiceController
{
    #[Route('GET', '/invoices/{id}')]
    public function show(string $id): array
    {
        return ['invoice_id' => $id];
    }
}
```

## Generators (`yield`) for Memory-Safe Streaming
Use generators to process large datasets or database cursors lazily in constant `O(1)` memory.

```php
<?php

declare(strict_types=1);

/**
 * @return Generator<int, string>
 */
function readCsvLines(string $filePath): Generator
{
    $file = new SplFileObject($filePath, 'rb');
    $file->setFlags(SplFileObject::READ_CSV | SplFileObject::SKIP_EMPTY);
    foreach ($file as $row) {
        if (is_array($row) && isset($row[0])) {
            yield (string) $row[0];
        }
    }
}
```

## Fibers for Cooperative Multitasking
Fibers allow pausable execution frames (`Fiber::suspend()` / `$fiber->resume()`) used by async runtimes like Revolt, Amp, and ReactPHP.

```php
<?php

declare(strict_types=1);

$fiber = new Fiber(function (string $url): string {
    $payload = Fiber::suspend("await:{$url}");
    return "processed:" . (string) $payload;
});

$signal = $fiber->start('https://api.example.com/health');
$result = $fiber->resume('200 OK');
```

## Modern OOP: Traits, Interfaces, Constructors & Cloning
Use `readonly` classes for DTOs, `enum` for closed states, and `#[Override]` (PHP 8.3+) to guarantee method signatures match parent/interface contracts.

```php
<?php

declare(strict_types=1);

abstract class BaseHandler
{
    public function handle(array $input): bool
    {
        return !empty($input);
    }
}

final class OrderHandler extends BaseHandler
{
    #[Override]
    public function handle(array $input): bool
    {
        return isset($input['order_id']);
    }
}
```
