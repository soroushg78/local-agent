# The PDOException class

Represents an error raised by PDO. You should not throw a PDOException from your own code.

See also .

- **errorInfo**: Corresponds to PDO::errorInfo or PDOStatement::errorInfo

- **code**: SQLSTATE error code. Use PDOException::getCode to access it.
