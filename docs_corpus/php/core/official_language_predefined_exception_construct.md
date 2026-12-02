## Exception::__construct

Construct the exception

Constructs the Exception.

message The Exception message to throw. code The Exception code. previous The previous exception used for the exception chaining.

Calling the constructor of class Exception from a subclass ignores the default arguments, if the properties $code and $message are already set.

The message is NOT binary safe.
