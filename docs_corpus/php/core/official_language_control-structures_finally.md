## finally

A block may also be specified after or instead of blocks. Code within the block will always be executed after the and blocks, even if a or statement is encountered, or if a Throwable error is not caught or is rethrown. It will be executed prior to resuming the normal execution flow. The only exception to this rule is when the script is terminated abruptly, such as by a call to exit or by a fatal error (for example, when the maximum execution time is exceeded).

## Throwable error handling with a block

```php
<?php
function inverse($x) {
    return 1/$x;
}

try {
    echo inverse(5) . "\n";
} catch (DivisionByZeroError $e) {
    echo 'Caught error: ', $e->getMessage(), "\n";
} finally {
    echo "First finally.\n";
}

try {
    echo inverse(0) . "\n";
} catch (DivisionByZeroError $e) {
    echo 'Caught error: ', $e->getMessage(), "\n";
} finally {
    echo "Second finally.\n";
}

// Continue execution
echo "Hello World\n";

  
```

When the call stack is unwound after a Throwable error has been thrown, all blocks it encounters along the way will be executed. In other words, nested blocks are executed even if the Throwable error is not caught by an adjacent block.

## All blocks will be executed

```php
   
<?php
try {
    try {
        throw new Exception();
    } finally {
        echo "Inner finally\n";
    }
} catch (Exception $e) {
} finally {
    echo "Outer finally\n";
}

  
```

### Interaction between a block and a statement

One notable interaction is between the block and a statement. If a statement is encountered inside either the or the block, the block will still be executed. Moreover, the statement is evaluated when encountered, but the result will be returned after the block is executed. Additionally, if the block also contains a statement, the value from the block is returned.

### Interaction between in block and a previous

```php
<?php
function testReturnTry() {
    try {
        echo 'Within try', "\n";
        return 'try';
    } finally {
        echo 'Within finally', "\n";
        return 'finally';
    }
}

function testReturnCatch() {
    try {
        throw new Exception('foo');
    } catch (Exception $e) {
        echo 'Within catch', "\n";
        return 'catch';
    } finally {
        echo 'Within finally', "\n";
        return 'finally';
    }
}

echo testReturnTry(), "\n";
echo testReturnCatch(), "\n";

   
```

### Interaction between the block and

```php
<?php
function testReturnTry() {
    try {
        return 'try';
    } finally {
        echo 'finally ';
    }
}

function testReturnCatch() {
    try {
        throw new Exception('foo');
    } catch (Exception $e) {
        return 'catch';
    } finally {
        echo 'finally ';
    }
}

echo testReturnTry(), "\n";
echo testReturnCatch(), "\n";

   
```

A statement in a block also discards any exception that is being propagated when the block is executed: an exception thrown in the block that is not caught, or an exception thrown or rethrown in a block. No error is reported, and the function returns the value from the block as if no exception had been thrown.

### A in a block discards a rethrown exception

```php
<?php
function process() {
    try {
        throw new Exception('Original exception');
    } catch (Exception $e) {
        echo 'Caught: ', $e->getMessage(), "\n";
        throw $e;
    } finally {
        echo 'Within finally', "\n";
        return 'finally';
    }
}

try {
    echo process(), "\n";
} catch (Exception $e) {
    echo 'This is never reached', "\n";
}

   
```

Unlike , leaving a block with a break, continue or goto statement is not allowed, and results in a compile-time fatal error. Loops entirely contained within the block may still use break and continue.

### Interaction between a block and an exception thrown in a block

If both the block and the block throw an exception, the exception thrown from the block is the one that is propagated, and the exception thrown from the block will be used as its previous exception.

### Exception in try and in finally

```php
<?php

try {
    try {
        throw new Exception(message: 'Third', previous: new Exception('Fourth'));
    } finally {
        throw new Exception(message: 'First', previous: new Exception('Second'));
    }
} catch (Exception $e) {
    var_dump(
        $e->getMessage(),
        $e->getPrevious()->getMessage(),
        $e->getPrevious()->getPrevious()->getMessage(),
        $e->getPrevious()->getPrevious()->getPrevious()->getMessage(),
    );
}

   
```

### Behaviour of a block in a Generator

If, during the traversal of a generator, a Throwable error is thrown, the block within the generator will be executed, as it is the previous element of the call stack.

### block being run when an Exception has been thrown

```php
    
<?php
function generate()
{
    try {
        yield 1;
        yield 2;
    } catch (Exception $e) {
        echo 'catch';
    } finally {
        echo "finally\n";
    }
}

try {
    foreach (generate() as $i) {
        echo $i, "\n";
        throw new Exception();
    }
} catch (Exception $e) {
    echo 'outer catch';
}

   
```

It is possible to within a block, but if a Throwable error occurs and is not caught within the , a Cannot yield from finally in a force-closed generator Error is thrown.

### Error when ing in a block when an Exception has been thrown

```php
<?php
function generate()
{
    try {
        yield 1;
        yield 2;
    } catch (Exception $e) {
        echo 'catch';
    } finally {
        echo "finally\n";
        yield 3;
    }
}

try {
    foreach (generate() as $i) {
        echo $i, "\n";
        throw new Exception();
    }
} catch (Exception $e) {
    echo 'outer catch';
}

   
```

### Interaction between a block and a call to exit

When exit is called within a or a block, all blocks are skipped.

### Interaction between a block and exit called in a block

```php
<?php
try {
    echo 'quit';
    exit(0);
} finally {
    echo 'finally';
}

   
```

### Interaction between a block and exit called in a block

```php
<?php
try {
    throw new Exception('foo');
} catch (Exception $e) {
    echo 'catch';
    exit(0);
} finally {
    echo 'finally ';
}

   
```

### All blocks are skipped when exit is called

```php
<?php
try {
    try {
        echo 'quit';
        exit(0);
    } finally {
        echo 'inner finally ';
    }
} finally {
    echo 'outer finally';
}

   
```

When exit is called within a block, all outer blocks are skipped.

### Skipping an outer block by calling exit

```php
<?php
try {
    try {
        echo 'try', "\n";
    } finally {
        echo 'inner finally ';
        exit(0);
    }
} finally {
    echo 'outer finally';
}

   
```

#### Edge case of calling exit in a over a generator

This one edge case behaviour is highly dependent on which version of PHP the code is executed with.

```php
<?php
function generate()
{
    try {
        yield 1;
        yield 2;
    } catch (Exception $e) {
        echo 'catch';
    } finally {
        echo "inner finally\n";
    }
}

try {
    foreach (generate() as $i) {
        echo $i, "\n";
        exit(0);
    }
} finally {
    echo "outer finally\n";
}

    
```

Output of the above example prior to PHP 7.1.14, in PHP 7.2.0 and 7.2.1, and as of PHP 8.0.0

Output of the above example as of PHP 7.1.14 and 7.2.2, and prior to PHP 8.0.0
