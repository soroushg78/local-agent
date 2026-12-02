## GlobIterator::__construct

Construct a directory using glob

Constructs a new directory iterator from a glob expression.

pattern A glob pattern. flags Option flags, the flags may be a bitmask of the FilesystemIterator constants.

Throws an UnexpectedValueException if the directory does not exist.

Throws a ValueError if the directory is an empty string.

8.0.0 Now throws a ValueError if directory is an empty string; previously it threw a RuntimeException.

GlobIterator example <?php $iterator = new GlobIterator('*.dll', FilesystemIterator::KEY_AS_FILENAME); if (!$iterator->count()) { echo 'No matches'; } else { $n = 0; printf("Matched %d item(s)\r\n", $iterator->count()); foreach ($iterator as $item) { printf("[%d] %s\r\n", ++$n, $iterator->key()); } } ?> Matched 2 item(s) [1] php5ts.dll [2] php_gd2.dll

DirectoryIterator::__construct GlobIterator::count glob
