# PHP Standard Library (SPL), PDO, Security & PSR Standards

## Secure Database Access with PDO Prepared Statements
Never interpolate variables into SQL strings. Always use `PDO` with `ATTR_ERRMODE => PDO::ERRMODE_EXCEPTION`, `ATTR_EMULATE_PREPARES => false`, and parameter binding inside explicit transactions.

```php
<?php

declare(strict_types=1);

function transferFunds(PDO $pdo, int $fromId, int $toId, int $cents): void
{
    $pdo->beginTransaction();
    try {
        $debit = $pdo->prepare('UPDATE accounts SET balance = balance - :amt WHERE id = :id AND balance >= :amt');
        $debit->execute(['amt' => $cents, 'id' => $fromId]);
        if ($debit->rowCount() !== 1) {
            throw new RuntimeException('Insufficient funds.');
        }

        $credit = $pdo->prepare('UPDATE accounts SET balance = balance + :amt WHERE id = :id');
        $credit->execute(['amt' => $cents, 'id' => $toId]);

        $pdo->commit();
    } catch (Throwable $e) {
        if ($pdo->inTransaction()) {
            $pdo->rollBack();
        }
        throw $e;
    }
}
```

## Immutable Dates (`DateTimeImmutable`) & JSON Flags
Prefer `DateTimeImmutable` over `DateTime` to prevent accidental side effects, and always pass `JSON_THROW_ON_ERROR` to `json_encode()` / `json_decode()`.

```php
<?php

declare(strict_types=1);

$now = new DateTimeImmutable('now', new DateTimeZone('UTC'));
$expiresAt = $now->modify('+15 minutes');

$encoded = json_encode(
    ['expires_at' => $expiresAt->format(DateTimeInterface::ATOM)],
    JSON_THROW_ON_ERROR | JSON_UNESCAPED_SLASHES
);

/** @var array{expires_at: string} $decoded */
$decoded = json_decode($encoded, true, 512, JSON_THROW_ON_ERROR);
```

## Password Hashing (`password_hash` / `password_verify`) & Constant-Time Checks
Use `PASSWORD_ARGON2ID` or `PASSWORD_DEFAULT` and `hash_equals()` when comparing HMAC signatures or API tokens to prevent timing attacks.

```php
<?php

declare(strict_types=1);

$hash = password_hash($plainPassword, PASSWORD_ARGON2ID);
$isValidPassword = password_verify($plainPassword, $hash);

$expectedSig = hash_hmac('sha256', $payload, $secret);
$isValidWebhook = hash_equals($expectedSig, $incomingHeaderSig);
```

## Composer Autoloading (PSR-4) & Dependency Injection
Structure packages under `src/` mapped in `composer.json` (`"App\\": "src/"`), code against PSR interfaces (`Psr\Log\LoggerInterface`, `Psr\Http\Client\ClientInterface`), and use `declare(strict_types=1);` in every file.
