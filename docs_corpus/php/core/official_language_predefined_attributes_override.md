# The Override attribute

This attribute is used to indicate that a method, a property, or a class constant (including an enum case) is intended to override a method, a property, or a class constant of a parent class or that it implements a method, a property, or a class constant defined in an interface.

If no method, property, or class constant with the same name exists in a parent class or in an implemented interface a compile-time error will be emitted.

The attribute cannot be used on the __construct() method, which is exempt from signature checks.

# Usage with methods

```php
<?php

class Base {
    protected function foo(): void {}
}

final class Extended extends Base {
    #[\Override]
    protected function boo(): void {}
}

?>

    
```

# Usage with properties

```php
<?php

class Base {
    protected string $foo;
}

final class Extended extends Base {
    #[\Override]
    protected string $boo;
}

?>

    
```

# Usage with class constants

```php
<?php

class Base {
    protected const FOO = 'foo';
}

final class Extended extends Base {
    #[\Override]
    protected const BOO = 'boo';
}

?>

    
```
