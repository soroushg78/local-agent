# Apache HTTP Server: Content Negotiation

Apache HTTPD supports content negotiation as described in
    the HTTP/1.1 specification. It can choose the best
    representation of a resource based on the browser-supplied
    preferences for media type, languages, character set and
    encoding. It also implements a couple of features to give
    more intelligent handling of requests from browsers that send
    incomplete negotiation information.

    Content negotiation is provided by the
    mod_negotiation module, which is compiled in
    by default.

## About Content Negotiation

A resource may be available in several different
    representations. For example, it might be available in
    different languages or different media types, or a combination.
    One way of selecting the most appropriate choice is to give the
    user an index page, and let them select. However it is often
    possible for the server to choose automatically. This works
    because browsers can send, as part of each request, information
    about what representations they prefer. For example, a browser
    could indicate that it would like to see information in French,
    if possible, else English will do. Browsers indicate their
    preferences by headers in the request. To request only French
    representations, the browser would send

```apacheconf
Accept-Language: fr
```

Note that this preference will only be applied when there is
    a choice of representations and they vary by language.

As an example of a more complex request, this browser has
    been configured to accept French and English, but prefer
    French, and to accept various media types, preferring HTML over
    plain text or other text types, and preferring GIF or JPEG over
    other media types, but also allowing any other media type as a
    last resort:

```apacheconf
```apacheconf
Accept-Language: fr; q=1.0, en; q=0.5
Accept: text/html; q=1.0, text/*; q=0.8, image/gif; q=0.6, image/jpeg; q=0.6, image/*; q=0.5, */*; q=0.1
```
```

httpd supports 'server driven' content negotiation, as
    defined in the HTTP/1.1 specification. It fully supports the
    `Accept`, `Accept-Language`,
    `Accept-Charset` and `Accept-Encoding`
    request headers. httpd also supports 'transparent'
    content negotiation, which is an experimental negotiation
    protocol defined in RFC 2295 and RFC 2296. It does not offer
    support for 'feature negotiation' as defined in these RFCs.

A **resource** is a conceptual entity
    identified by a URI (RFC 2396). An HTTP server like Apache HTTP Server
    provides access to **representations** of the
    resource(s) within its namespace, with each representation in
    the form of a sequence of bytes with a defined media type,
    character set, encoding, etc. Each resource may be associated
    with zero, one, or more than one representation at any given
    time. If multiple representations are available, the resource
    is referred to as **negotiable** and each of its
    representations is termed a **variant**. The ways
    in which the variants for a negotiable resource vary are called
    the **dimensions** of negotiation.

## Negotiation in httpd

In order to negotiate a resource, the server needs to be
    given information about each of the variants. This is done in
    one of two ways:

- Using a type map (**i.e.**, a `*.var`
      file) which names the files containing the variants
      explicitly, or
- Using a 'MultiViews' search, where the server does an
      implicit filename pattern match and chooses from among the
      results.

## The Negotiation Methods

After httpd has obtained a list of the variants for a given
    resource, either from a type-map file or from the filenames in
    the directory, it invokes one of two methods to decide on the
    'best' variant to return, if any. It is not necessary to know
    any of the details of how negotiation actually takes place in
    order to use httpd's content negotiation features. However the
    rest of this document explains the methods used for those
    interested.

There are two negotiation methods:

- **Server driven negotiation with the httpd
      algorithm** is used in the normal case. The httpd
      algorithm is explained in more detail below. When this
      algorithm is used, httpd can sometimes 'fiddle' the quality
      factor of a particular dimension to achieve a better result.
      The ways httpd can fiddle quality factors is explained in
      more detail below.
- **Transparent content negotiation** is used
      when the browser specifically requests this through the
      mechanism defined in RFC 2295. This negotiation method gives
      the browser full control over deciding on the 'best' variant,
      the result is therefore dependent on the specific algorithms
      used by the browser. As part of the transparent negotiation
      process, the browser can ask httpd to run the 'remote
      variant selection algorithm' defined in RFC 2296.

## Fiddling with Quality
    Values

httpd sometimes changes the quality values from what would
    be expected by a strict interpretation of the httpd
    negotiation algorithm above. This is to get a better result
    from the algorithm for browsers which do not send full or
    accurate information. Some of the most popular browsers send
    `Accept` header information which would otherwise
    result in the selection of the wrong variant in many cases. If a
    browser sends full and correct information these fiddles will not
    be applied.

## Extensions to Transparent Content
Negotiation

httpd extends the transparent content negotiation protocol (RFC
2295) as follows. A new `{encoding ..}` element is used in
variant lists to label variants which are available with a specific
content-encoding only. The implementation of the RVSA/1.0 algorithm
(RFC 2296) is extended to recognize encoded variants in the list, and
to use them as candidate variants whenever their encodings are
acceptable according to the `Accept-Encoding` request
header. The RVSA/1.0 implementation does not round computed quality
factors to 5 decimal places before choosing the best variant.

## Note on hyperlinks and naming conventions

If you are using language negotiation you can choose between
    different naming conventions, because files can have more than
    one extension, and the order of the extensions is normally
    irrelevant (see the mod_mime documentation
    for details).

A typical file has a MIME-type extension (**e.g.**,
    `html`), maybe an encoding extension (**e.g.**,
    `gz`), and of course a language extension
    (**e.g.**, `en`) when we have different
    language variants of this file.

Examples:

- foo.en.html
- foo.html.en
- foo.en.html.gz

Here some more examples of filenames together with valid and
    invalid hyperlinks:

Looking at the table above, you will notice that it is always
    possible to use the name without any extensions in a hyperlink
    (**e.g.**, `foo`). The advantage is that you
    can hide the actual type of a document rsp. file and can change
    it later, **e.g.**, from `html` to
    `shtml` or `cgi` without changing any
    hyperlink references.

If you want to continue to use a MIME-type in your
    hyperlinks (**e.g.** `foo.html`) the language
    extension (including an encoding extension if there is one)
    must be on the right hand side of the MIME-type extension
    (**e.g.**, `foo.html.en`).

## Note on Caching

When a cache stores a representation, it associates it with
    the request URL. The next time that URL is requested, the cache
    can use the stored representation. But, if the resource is
    negotiable at the server, this might result in only the first
    requested variant being cached and subsequent cache hits might
    return the wrong response. To prevent this, httpd normally
    marks all responses that are returned after content negotiation
    as non-cacheable by HTTP/1.0 clients. httpd also supports the
    HTTP/1.1 protocol features to allow caching of negotiated
    responses.

For requests which come from a HTTP/1.0 compliant client
    (either a browser or a cache), the directive `CacheNegotiatedDocs` can be
    used to allow caching of responses which were subject to
    negotiation. This directive can be given in the server config or
    virtual host, and takes no arguments. It has no effect on requests
    from HTTP/1.1 clients.

For HTTP/1.1 clients, httpd sends a `Vary` HTTP
    response header to indicate the negotiation dimensions for the
    response.  Caches can use this information to determine whether a
    subsequent request can be served from the local copy.  To
    encourage a cache to use the local copy regardless of the
    negotiation dimensions, set the `force-no-vary` environment variable.
