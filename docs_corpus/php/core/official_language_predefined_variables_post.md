## $_POST

Form data from HTTP POST requests

An associative array of variables passed to the current script via the HTTP POST method when using application/x-www-form-urlencoded or multipart/form-data as the HTTP Content-Type in the request.

$_POST example <?php echo 'Hello ' . htmlspecialchars($_POST["name"]) . '!'; ?> Assuming the user sent a POST request with name=Hannes in the body. Hello Hannes!

To read POST data sent with other content types (e.g. application/json or application/xml) php://input must be used. Unlike $_POST, which only works with application/x-www-form-urlencoded and multipart/form-data, php://input provides direct access to the raw data from the body of the request.

Handling external variables The filter extension
