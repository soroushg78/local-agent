## PDOStatement::getAttribute

Retrieve a statement attribute

```php
public mixedPDOStatement::getAttribute intname
```

Gets an attribute of the statement. Currently, no generic attributes exist but only driver specific: PDO::ATTR_CURSOR_NAME (Firebird and ODBC specific): Get the name of the cursor for UPDATE ... WHERE CURRENT OF. Pdo\Pgsql::ATTR_RESULT_MEMORY_SIZE (PostgreSQL specific, available as of PHP 8.4.0): Get the amount of memory, in bytes, allocated to the query result. Note that driver specific attributes must not be used with other drivers.

name The attribute to query.

Returns the attribute value.

PDO::getAttribute PDO::setAttribute PDOStatement::setAttribute
