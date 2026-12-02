# Apache HTTP Server: Apache httpd Tutorial: Introduction to Server Side Includes

Server Side Includes (SSI) provide a way to add dynamic content to
existing HTML documents without requiring a full application framework.
They are particularly useful for inserting common elements — headers,
footers, navigation, timestamps — into otherwise static pages.

## Introduction

SSI lets you drop simple directives into your HTML files that
    the server evaluates before sending the page to the client. This
    is a lightweight way to keep shared content (like a site-wide
    footer or a "last modified" timestamp) in one place, without
    needing a template engine or application server.

This document covers configuring httpd to permit SSI, basic
    SSI directives for common tasks, and some more advanced
    techniques including variables and conditional expressions.

## What are SSI?

SSI directives are HTML comments with a specific syntax that
    mod_include recognizes and evaluates before the
    page is sent to the client. They look like this:

```apacheconf
```apacheconf
<!--#echo var="DATE_LOCAL" -->
```
```

When the page is served, this fragment is replaced with its
    value:

```apacheconf
Thursday, 18-Jun-2026 14:22:07 EDT
```

Because the directives are embedded in HTML comments, if SSI
    is not enabled, browsers ignore them (though they remain
    visible in the page source).

## Configuring your server to permit SSI

To enable SSI processing, add the following directive to your
    `httpd.conf` file or to a `.htaccess`
    file:

```apacheconf
```apacheconf
Options +Includes
```
```

This tells httpd to parse files for SSI directives. Since most
    configurations contain multiple `Options` directives that can override each other, apply
    this to the specific directory where you want SSI enabled.

You also need to tell httpd which files to parse. There are
    two common approaches.

The first is to designate a file extension (typically
    `.shtml`) for SSI-enabled pages:

```apacheconf
```apacheconf
AddType text/html .shtml
AddOutputFilter INCLUDES .shtml
```
```

The disadvantage here is that adding SSI to an existing page
    requires renaming the file (and updating all links to it) to use
    the `.shtml` extension.

The second approach uses the `XBitHack` directive:

```apacheconf
```apacheconf
XBitHack on
```
```

`XBitHack` tells
    httpd to parse any file that has its execute bit set. To enable
    SSI on an existing page, make the file executable:

```apacheconf
```apacheconf
chmod +x pagename.html
```
```

> **Note:** Avoid configuring httpd to parse **all** `.html`
    files for SSI directives. This forces the server to read through
    every HTML file it serves, even those without any SSI content,
    which adds unnecessary overhead.

On Windows, there is no execute bit, so the
    `XBitHack` approach is
    not available. Use the file-extension method instead.

By default, httpd does not send the last-modified date or
    content-length headers on SSI pages, since these values are
    difficult to calculate for dynamic content. This can prevent
    caching and result in slower perceived performance. Two
    approaches can help:

- Use `XBitHack Full`, which tells httpd to
      determine the last-modified date from the originally requested
      file, ignoring the modification dates of included files.
- Use mod_expires to set an explicit
      expiration time, letting browsers and proxies know the content
      is safe to cache.

## Basic SSI directives

SSI directives use the following syntax:

```apacheconf
```apacheconf
<!--#function attribute=value attribute=value ... -->
```
```

If SSI is correctly configured, the directive is replaced with
    its output. If not, it remains as an HTML comment — invisible to
    the end user but present in the source.

## Additional examples

The following are practical examples of common SSI use
    cases.

## Other config options

In addition to `timefmt`, the `config`
    function supports two other attributes.

The `errmsg` attribute changes the error message
    displayed when an SSI directive fails. The default is:

```apacheconf
[an error occurred while processing this directive]
```

You can replace it with something more appropriate for your
    site:

```apacheconf
```apacheconf
<!--#config errmsg="[Content unavailable]" -->
```
```

The `sizefmt` attribute controls how file sizes
    are formatted: `bytes` for a full byte count, or
    `abbrev` for an abbreviated form in KB or MB.

## Executing commands

The `exec` function can run a shell command and
    include its output in the page. On Unix-like systems, the
    command is executed via `/bin/sh`; on Windows, via
    the command shell.

```apacheconf
```apacheconf
<pre>
<!--#exec cmd="ls" -->
</pre>
```
```

> **Note:** The `exec` feature is a significant security risk. It
    executes arbitrary commands with the permissions of the web
    server process. If users can edit content on your site, ensure
    this feature is disabled by using `IncludesNOEXEC`
    instead of `Includes` in the `Options` directive.

## Advanced SSI techniques

Beyond simple content inclusion, SSI supports variables and
    conditional expressions, making it possible to generate
    different content based on the request context.

## Conclusion

For sites that are mostly static but need a few dynamic
    touches, SSI avoids the overhead of setting up a full
    application stack. It requires only mod_include
    and a few lines of configuration to get started.
