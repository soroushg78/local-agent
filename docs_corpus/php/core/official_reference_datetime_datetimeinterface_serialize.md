## DateTime::__serialize

## DateTimeImmutable::__serialize

## DateTimeInterface::__serialize

Serialize a DateTime

```php
public arrayDateTime::__serialize
```

```php
public arrayDateTimeImmutable::__serialize
```

```php
public arrayDateTimeInterface::__serialize
```

The __serialize() handler.

The serialized representation of the DateTime object.

### DateTime::__serialize example

```php
<?php

class CustomDateTimeImmutable extends DateTimeImmutable
{
    #[\Override]
    public function __serialize(): array
    {
        return [
            'date' => $this->format(DateTimeInterface::W3C),
            'timestamp' => $this->getTimestamp(),
            'timezone' => $this->getTimeZone()->getName(),
            'to' => 'Drink a cup of coffee',
        ];
    }
}

$date = new CustomDateTimeImmutable('2025-03-27');
var_dump(serialize($date));

   
```

An Error is thrown when attempting to unserialize a custom DateTime object if __serialize() is defined but __unserialize() is missing.
