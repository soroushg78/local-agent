## $_GET

Query string variables

An associative array of variables passed to the current script via the URL parameters (also known as the query string). Note that this array is populated whenever a query string is present, regardless of the HTTP request method.

$_GET example <?php echo 'Hello ' . htmlspecialchars($_GET["name"]) . '!'; ?> Assuming the user entered http://example.com/?name=Hannes. Hello Hannes!

The values in $_GET are automatically passed through urldecode.

Handling external variables The filter extension
