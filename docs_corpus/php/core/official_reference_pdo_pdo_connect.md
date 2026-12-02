## PDO::connect

Connect to a database and return a PDO subclass for drivers that support it

```php
public static staticPDO::connect stringdsn stringnullusername`null` #[\SensitiveParameter]stringnullpassword`null` arraynulloptions`null`
```

Creates an instance of a PDO subclass for the database being connected to, if it exists, otherwise returns a generic PDO instance.

Returns an instance of a PDO subclass for the corresponding PDO driver if it exists, or a generic PDO instance.
