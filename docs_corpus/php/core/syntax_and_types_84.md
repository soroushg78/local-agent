# PHP 8.4 Modern Syntax & Type System

## Strict Types, Scalar & Union Types
PHP 8.4 enforces strict typing per file when `declare(strict_types=1);` is declared as the first statement. Union types (`A|B`), intersection types (`A&B`), DNF types (`(A&B)|null`), `mixed`, `never`, and `readonly` properties ensure compile-time and runtime safety.

```php
<?php

declare(strict_types=1);

interface SerializablePayload {
    public function toArray(): array;
}

interface Identifiable {
    public function id(): string;
}

final readonly class AuditRecord
{
    public function __construct(
        public string $actorId,
        public (SerializablePayload&Identifiable)|null $subject = null,
        public int|float $score = 0,
    ) {}
}
```

## PHP 8.4 Property Hooks (`get` / `set`)
Property hooks replace boilerplate getters and setters directly on class and interface properties while remaining binary-compatible with direct property access.

```php
<?php

declare(strict_types=1);

class UserProfile
{
    public string $email {
        set (string $value) {
            $normalized = strtolower(trim($value));
            if (!filter_var($normalized, FILTER_VALIDATE_EMAIL)) {
                throw new InvalidArgumentException("Invalid email: {$value}");
            }
            $this->email = $normalized;
        }
    }

    public string $fullName {
        get => "{$this->firstName} {$this->lastName}";
    }

    public function __construct(
        public string $firstName,
        public string $lastName,
        string $email,
    ) {
        $this->email = $email;
    }
}
```

## Asymmetric Visibility (`public private(set)`)
PHP 8.4 introduces separate read and write visibility modifiers for properties (`public private(set)` or `public protected(set)`), allowing immutable external APIs without blocking internal mutations.

```php
<?php

declare(strict_types=1);

class OrderLedger
{
    public private(set) int $totalCents = 0;

    public protected(set) string $status = 'pending';

    public function addLineItem(int $cents): void
    {
        if ($cents <= 0) {
            throw new DomainException('Amount must be positive.');
        }
        $this->totalCents += $cents;
    }
}
```

## Backed Enums & Pattern Matching (`match`)
Backed enums (`string` or `int`) pair cleanly with exhaustive `match` expressions, replacing error-prone `switch` fallthroughs.

```php
<?php

declare(strict_types=1);

enum PaymentStatus: string
{
    case Pending = 'pending';
    case Paid = 'paid';
    case Failed = 'failed';
    case Refunded = 'refunded';

    public function isTerminal(): bool
    {
        return match ($this) {
            self::Paid, self::Failed, self::Refunded => true,
            self::Pending => false,
        };
    }
}
```

## PHP 8.4 Array Helper Functions
PHP 8.4 adds `array_find()`, `array_find_key()`, `array_any()`, and `array_all()` directly to the standard library, eliminating `foreach` boilerplate.

```php
<?php

declare(strict_types=1);

$users = [
    ['id' => 1, 'role' => 'viewer', 'active' => true],
    ['id' => 2, 'role' => 'admin', 'active' => true],
];

$admin = array_find($users, fn (array $u): bool => $u['role'] === 'admin');
$hasAdmin = array_any($users, fn (array $u): bool => $u['role'] === 'admin');
$allActive = array_all($users, fn (array $u): bool => $u['active'] === true);
```
