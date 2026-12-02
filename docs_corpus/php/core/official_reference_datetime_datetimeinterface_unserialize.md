## DateTime::__unserialize

## DateTimeImmutable::__unserialize

## DateTimeInterface::__unserialize

Unserialize an Datetime

```php
public voidDateTime::__unserialize arraydata
```

```php
public voidDateTimeImmutable::__unserialize arraydata
```

```php
public voidDateTimeInterface::__unserialize arraydata
```

The __unserialize() handler.

- **data**: The serialized DateTime.

### DateTime::__unserialize example

```php
<?php

class CustomDateTimeImmutable extends DateTimeImmutable
{
    #[\Override]
    public function __unserialize(array $data): void
    {
        echo "Time to `{$data['to']}`:\n\n";

        parent::__construct($data['date'], new DateTimeZone($data['timezone']));
    }
}

$serializedData = 'O:23:"CustomDateTimeImmutable":4:{s:4:"date";s:25:"2025-03-27T00:00:00+00:00";s:9:"timestamp";i:1743033600;s:8:"timezone";s:3:"UTC";s:2:"to";s:21:"Drink a cup of coffee";}';

var_dump(unserialize($serializedData));

   
```

An Error is thrown when attempting to unserialize a custom DateTime object if __serialize() is defined but __unserialize() is missing.
