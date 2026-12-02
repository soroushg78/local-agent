## $argv

Array of arguments passed to script

Contains an array of all the arguments passed to the script when running from the command line.

The first argument $argv[0] is always the name that was used to run the script.

This variable is not available when register_argc_argv is disabled.

To test if a script is being run from the command line, php_sapi_name should be used instead of checking whether $argv or $_SERVER['argv'] is set.

$argv example <?php var_dump($argv); ?> When executing the example with: php script.php arg1 arg2 arg3 array(4) { [0]=> string(10) "script.php" [1]=> string(4) "arg1" [2]=> string(4) "arg2" [3]=> string(4) "arg3" }

This is also available as $_SERVER['argv'].

getopt $argc
