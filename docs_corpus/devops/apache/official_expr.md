# Apache HTTP Server: Expressions in Apache HTTP Server

Historically, there are several syntax variants for expressions
    used to express a condition in the different modules of the Apache
    HTTP Server.  There is some ongoing effort to only use a single
    variant, called **ap_expr**, for all configuration directives.
    This document describes the **ap_expr** expression parser.
    
    The **ap_expr** expression is intended to replace most other
    expression variants in HTTPD. For example, the deprecated `SSLRequire` expressions can be replaced
    by Require expr.

## Grammar in Backus-Naur Form notation

Backus-Naur
      Form (BNF) is a notation technique for context-free grammars,
      often used to describe the syntax of languages used in computing.
      In most cases, expressions are used to express boolean values.
      For these, the starting point in the BNF is `cond`.
      Directives like `ErrorDocument`,
      `Require`,
      `AuthName`,
      `Redirect`,
      `Header`,
      `CryptoKey` or
      `LogMessage` accept expressions
      that evaluate to a string value. For those, the starting point in
      the BNF is `string`.

## Variables

The expression parser provides a number of variables of the form
    `%{HTTP_HOST}`. Note that the value of a variable may depend
    on the phase of the request processing in which it is evaluated.  For
    example, an expression used in an `<If >`
    directive is evaluated before authentication is done. Therefore,
    `%{REMOTE_USER}` will not be set in this case.

For information on setting and manipulating request environment
    variables (using `SetEnv`,
    `SetEnvIf`,
    mod_rewrite's `[E=...]` flag, and
    others), see Environment Variables in Apache httpd.

The following variables provide the values of the named HTTP request
    headers. The values of other headers can be obtained with the
    `req` function. Using these
    variables may cause the header name to be added to the Vary
    header of the HTTP response, except where otherwise noted for the
    directive accepting the expression. The `req_novary`
    function may be used to circumvent this
    behavior.

Other request related variables

Misc variables

Some modules register additional variables, see e.g.
    mod_ssl.

Any variable can be embedded in a **string**, both in quoted
    strings from boolean expressions but also in string expressions,
    resulting in the concatenation of the constant and dynamic parts as
    expected.

There exists another form of variables (temporaries) expressed like
    `%{:**word**:}` and which allow embedding of the more
    powerful **word** syntax (and constructs) in both type of expressions,
    without colliding with the constant part of such strings. They are mainly
    useful in string expressions though, since the **word** is directly
    available in boolean expressions already. By using this form of variables,
    one can evaluate regexes, substitutions, join and/or split strings and
    lists in the scope of string expressions, hence construct complex strings
    dynamically.

## Binary operators

With the exception of some built-in comparison operators, binary
    operators have the form "`-[a-zA-Z][a-zA-Z0-9_]+`", i.e. a
    minus and at least two characters. The name is not case sensitive.
    Modules may register additional binary operators.

## Unary operators

Unary operators take one argument and have the form
    "`-[a-zA-Z]`", i.e. a minus and one character.
    The name **is** case sensitive.
    Modules may register additional unary operators.

The operators marked as "restricted" are not available in some modules
    like mod_include.

## Functions

Normal string-valued functions take one string as argument and return
    a string. Functions names are not case sensitive.
    Modules may register additional functions.

The functions marked as "restricted" in the final column are not 
    available in some modules like mod_include.

The functions marked as "ordering" in the final column require some
    consideration for the ordering of different components of the server,
    especially when the function is used within the 
    <`If`> directive which is
    evaluated relatively early.

> **Note:** Environment variable ordering
    When environment variables are looked up within an 
    <`If`> condition, it's important 
    to consider how extremely early in request processing that this 
    resolution occurs. As a guideline, any directive defined outside of virtual host 
    context (directory, location, htaccess) is not likely to have yet had a 
    chance to execute. `SetEnvIf`
    in virtual host scope is one directive that runs prior to this resolution
    
    
    When `reqenv` is used outside of <`If`>, the resolution will generally occur later, but the 
    exact timing depends on the directive the expression has been used within.

The `reqenv` function can be used to test
    special-purpose environment variables
    (such as `no-gzip`, `nokeepalive`, etc.) as
    well as any variables set via SetEnv,
    SetEnvIf, or mod_rewrite.

When the functions `req` or `http` are used,
    the header name will automatically be added to the Vary header of the
    HTTP response, except where otherwise noted for the directive accepting
    the expression. The `req_novary` function can be used to
    prevent names from being added to the Vary header.

In addition to string-valued functions, there are also
    list-valued functions which take one string as argument and return a
    list, i.e. a list of strings. The list can be used with the
    special `-in` operator.  Functions names are not case
    sensitive.  Modules may register additional functions.

There are no built-in list-valued functions. mod_ssl
    provides `PeerExtList`.  See the description of
    `SSLRequire` for details
    (but `PeerExtList` is also usable outside
    of `SSLRequire`).

## Other

## Comparison with SSLRequire

The **ap_expr** syntax is mostly a superset of the syntax of the
    deprecated `SSLRequire` directive.
    The differences are described in `SSLRequire`'s documentation.

## Version History

The `req_novary` function
    is available for versions 2.4.4 and later.

The `SERVER_PROTOCOL_VERSION`,
    `SERVER_PROTOCOL_VERSION_MAJOR` and
    `SERVER_PROTOCOL_VERSION_MINOR`
    variables
    are available for versions 2.4.72 and later.

## Example expressions

The following examples show how expressions might be used to
    evaluate requests:
