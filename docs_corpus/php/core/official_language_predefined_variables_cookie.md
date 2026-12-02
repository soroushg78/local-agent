## $_COOKIE

HTTP Cookies

An associative array of variables passed to the current script via HTTP Cookies.

$_COOKIE example <?php echo 'Hello ' . htmlspecialchars($_COOKIE["name"]) . '!'; ?> Assuming the "name" cookie has been set earlier Hello Hannes!

setcookie Handling external variables The filter extension
