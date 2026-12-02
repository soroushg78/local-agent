## SplFileObject::fscanf

Parses input from file according to a format

```php
public arrayintnullSplFileObject::fscanf stringformat mixedvars
```

Reads a line from the file and interprets it according to the specified format.

Any whitespace in the format string matches any whitespace in the line from the file. This means that even a tab (\t) in the format string can match a single space character in the input stream.

- **vars**: The optional assigned values.

If only one parameter is passed to this method, the values parsed will be returned as an array. Otherwise, if optional parameters are passed, the method will return the number of assigned values. The optional parameters must be passed by reference.

If there are more substrings expected in the format than there are available in the line read from the file, `null` will be returned.

When optional parameters are used and the end of the line read from the file is reached before any value has been parsed, -1 is returned.

### SplFileObject::fscanf example

```php
<?php
$file = new SplFileObject("misc.txt");
while ($userinfo = $file->fscanf("%s %s %s")) {
   list ($name, $profession, $countrycode) = $userinfo;
   // Do something with $name $profession $countrycode
}
?>

   
```

Contents of users.txt

```php
javier   argonaut    pe
hiroshi  sculptor    jp
robert   slacker     us
luigi    florist     it

   
```
