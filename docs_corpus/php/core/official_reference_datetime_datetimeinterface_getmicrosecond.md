## DateTimeInterface::getMicrosecond

## DateTimeImmutable::getMicrosecond

## DateTime::getMicrosecond

Gets the microsecond part of the Unix timestamp

```php
public intDateTimeInterface::getMicrosecond
```

```php
public intDateTimeImmutable::getMicrosecond
```

```php
public intDateTime::getMicrosecond
```

Gets the microsecond part of the Unix timestamp.

Returns the microsecond part of the Unix timestamp representing the date.

### DateTimeInterface::getMicrosecond example

```php
<?php
$date = new DateTimeImmutable('2024-01-01 12:34:56.789123');
var_dump($date->format('u'));
var_dump($date->getMicrosecond());
?>

   
```
