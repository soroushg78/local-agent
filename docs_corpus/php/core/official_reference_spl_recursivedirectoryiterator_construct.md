## RecursiveDirectoryIterator::__construct

Constructs a RecursiveDirectoryIterator

Constructs a RecursiveDirectoryIterator for the provided directory.

directory The path of the directory to be iterated over. flags Flags may be provided which will affect the behavior of some methods. A list of the flags can found under FilesystemIterator predefined constants. They can also be set later with FilesystemIterator::setFlags.

Throws an UnexpectedValueException if the directory does not exist.

Throws a ValueError if the directory is an empty string.

8.0.0 Now throws a ValueError if directory is an empty string; previously it threw a RuntimeException.

RecursiveDirectoryIterator example <?php $directory = '/tmp'; $it = new RecursiveIteratorIterator(new RecursiveDirectoryIterator($directory)); $it->rewind(); while($it->valid()) { if (!$it->isDot()) { echo 'SubPathName: ' . $it->getSubPathName() . "\n"; echo 'SubPath: ' . $it->getSubPath() . "\n"; echo 'Key: ' . $it->key() . "\n\n"; } $it->next(); } ?> SubPathName: fruit/apple.xml SubPath: fruit Key: /tmp/fruit/apple.xml SubPathName: stuff.xml SubPath: Key: /tmp/stuff.xml SubPathName: veggies/carrot.xml SubPath: veggies Key: /tmp/veggies/carrot.xml

FilesystemIterator::__construct RecursiveIteratorIterator::__construct FilesystemIterator predefined constants
