## compact

Create array containing variables and their values

```php
arraycompact arraystringvar_name arraystringvar_names
```

Creates an array containing variables and their values.

For each of these, compact looks for a variable with that name in the current symbol table and adds it to the output array such that the variable name becomes the key and the contents of the variable become the value for that key. In short, it does the opposite of extract.

Before PHP 7.3, any strings that are not set will silently be skipped.

var_name var_names compact takes a variable number of parameters. Each parameter can be either a string containing the name of the variable, or an array of variable names. The array can contain other arrays of variable names inside it; compact handles it recursively.

Returns the output array with all the variables added to it.

compact issues an E_WARNING level error if a given string refers to an unset variable.

compact example <?php $city = "San Francisco"; $state = "CA"; $event = "SIGGRAPH"; $location_vars = array("city", "state"); $result = compact("event", $location_vars); print_r($result); ?> Array ( [event] => SIGGRAPH [city] => San Francisco [state] => CA )

### Gotcha

Because variable variables may not be used with PHP's Superglobal arrays within functions, the Superglobal arrays may not be passed into compact.

extract
