## PDO::getAvailableDrivers

## pdo_drivers

Return an array of available PDO drivers

```php
public static arrayPDO::getAvailableDrivers
```

```php
arraypdo_drivers
```

This function returns all currently available PDO drivers which can be used in the DSN parameter of PDO::__construct.

PDO::getAvailableDrivers returns an array of PDO driver names. If no drivers are available, it returns an empty array.

A PDO::getAvailableDrivers example <?php print_r(PDO::getAvailableDrivers()); ?> Array ( [0] => mysql [1] => sqlite )
