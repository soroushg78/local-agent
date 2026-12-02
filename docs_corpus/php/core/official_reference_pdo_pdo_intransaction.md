## PDO::inTransaction

Checks if inside a transaction

```php
public boolPDO::inTransaction
```

Checks if a transaction is currently active within the driver. This method only works for database drivers that support transactions.

Returns `true` if a transaction is currently active, and `false` if not.
