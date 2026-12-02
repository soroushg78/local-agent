# Apache HTTP Server: Configuration Sections

Directives in the configuration files may apply to the
entire server, or they may be restricted to apply only to particular
directories, files, hosts, or URLs.  This document describes how to
use configuration section containers or `.htaccess` files
to change the scope of other configuration directives.

## Types of Configuration Section Containers

There are two basic types of containers.  Most containers are
evaluated for each request.  The enclosed directives are applied only
for those requests that match the containers.  The `IfDefine`, `IfModule`, and
`IfVersion`
containers, on the other hand, are evaluated only at server startup
and restart.  If their conditions are true at startup, then the
enclosed directives will apply to all requests.  If the conditions are
not true, the enclosed directives will be ignored.

The `IfDefine` directive
encloses directives that will only be applied if an appropriate
parameter is defined on the `httpd` command line, 
or with a `Define` directive. For example,
with the following configuration, all requests will be redirected
to another site only if the server is started using
`httpd -DClosedForNow`:

The `IfModule`
directive is very similar, except it encloses directives that will
only be applied if a particular module is available in the server.
The module must either be statically compiled in the server, or it
must be dynamically compiled and its `LoadModule` line must be earlier in the
configuration file.  This directive should only be used if you need
your configuration file to work whether or not certain modules are
installed.  It should not be used to enclose directives that you want
to work all the time, because it can suppress useful error messages
about missing modules.

In the following example, the `MimeMagicFile` directive will be
applied only if mod_mime_magic is available.

The `IfVersion`
directive is very similar to `IfDefine` and `IfModule`, except it encloses directives that will
only be applied if a particular version of the server is executing.  This
module is designed for the use in test suites and large networks which have to
deal with different httpd versions and different configurations.

`IfDefine`,
`IfModule`, and the
`IfVersion`
can apply negative conditions by preceding their test with "!".
Also, these sections can be nested to achieve more complex
restrictions.

## Filesystem, Webspace, and Boolean Expressions

The most commonly used configuration section containers are the
ones that change the configuration of particular places in the
filesystem or webspace.  First, it is important to understand the
difference between the two.  The filesystem is the view of your disks
as seen by your operating system.  For example, in a default install,
Apache httpd resides at `/usr/local/apache2` in the Unix
filesystem or `"c:/Program Files/Apache Group/Apache2"` in
the Windows filesystem.  (Note that forward slashes should always be
used as the path separator in Apache httpd configuration files, even for Windows.)  In contrast,
the webspace is the view of your site as delivered by the web server
and seen by the client.  So the path `/dir/` in the
webspace corresponds to the path
`/usr/local/apache2/htdocs/dir/` in the filesystem of a
default Apache httpd install on Unix.  The webspace need not map directly to
the filesystem, since webpages may be generated dynamically
from databases or other locations.

## Virtual Hosts

The `VirtualHost`
container encloses directives that apply to specific hosts.
This is useful when serving multiple hosts from the same machine
with a different configuration for each.  For more information,
see the Virtual Host Documentation.

## Proxy

The `Proxy`
and `ProxyMatch`
containers apply enclosed configuration directives only
to sites accessed through mod_proxy's proxy server
that match the specified URL. For example, the following configuration
will allow only a subset of clients to access the
`www.example.com` website using the proxy server:

## What Directives are Allowed?

To find out what directives are allowed in what types of
configuration sections, check the Context of the directive.
Everything that is allowed in
`Directory`
sections is also syntactically allowed in
`DirectoryMatch`,
`Files`,
`FilesMatch`,
`Location`,
`LocationMatch`,
`Proxy`,
and `ProxyMatch`
sections.  There are some exceptions, however:

- The `AllowOverride` directive
works only in `Directory`
sections.
- The `FollowSymLinks` and
`SymLinksIfOwnerMatch` `Options` work only in `Directory` sections or
`.htaccess` files.
- The `Options` directive cannot
be used in `Files`
and `FilesMatch`
sections.

## How the sections are merged

The configuration sections are applied in a very particular order.
Since this can have important effects on how configuration directives
are interpreted, it is important to understand how this works.

The order of merging is:

- `Directory` (except regular expressions)
      and `.htaccess` done simultaneously (with
      `.htaccess`, if allowed, overriding
      `Directory`)
- `DirectoryMatch`
      (and `<Directory "~">`)
- `Files` and `FilesMatch` done
      simultaneously
- `Location`
      and `LocationMatch` done simultaneously
- `If` sections, even when
      they are enclosed in any of the preceding contexts.

Some important remarks:

- Apart from `Directory`, within each group the sections are
        processed in the order they appear in the configuration files.
        For example, a request for **/foo/bar** will match
        `<Location "/foo/bar">` and 
        `<Location "/foo">` (group 4 in this case):
        both sections will be evaluated
        but in the order they appear in the configuration files.
- `Directory`
        (group 1 above) is processed in the order shortest directory
        component to longest (regardless of the order in which they
        appear in the configuration file). For example,
        `<Directory "/var/web/dir">` will be processed before
        `<Directory "/var/web/dir/subdir">`.
- If multiple `Directory` sections apply
        to the same directory they are processed in the configuration file
        order. The same applies when multiple
        `DirectoryMatch`,
        `Files`,
        `FilesMatch`,
        `Location`, or
        `LocationMatch`
        sections match the same resource.
- Configurations included via the `Include` directive will be treated as if
        they were inside the including file at the location of the
        `Include` directive.
- Sections inside `VirtualHost` sections
        are applied **after** the corresponding sections outside
        the virtual host definition. This allows virtual hosts to
        override the main server configuration.  Note that unlike the
        other section types, only one
        `VirtualHost`
        is selected per request — directives from multiple matching
        vhosts are never merged.  See
        virtual host matching
        for details on how a vhost is selected.
- When the request is served by mod_proxy, the
        `Proxy`
        container takes the place of the `Directory` container in the processing
        order.
- Caution should be exercised when mixing related configuration
        directives inside and outside of `If` because of the effect on merging order.  Explicit use
        of `Else` can help.
- When `If` is 
        used in `.htaccess`, the enclosed directives in a parent 
        directory will be merged **after** non-enclosed directives in a 
        subdirectory.
- Caution: <Limit> inside
        <Location> can silently grant access
        Using `Limit`
        inside a `Location`
        section to restrict authorization to specific HTTP methods can have
        unexpected results.  For methods not listed in the
        `Limit`, the
        enclosing `Location`
        section is treated as having no authorization requirements — which
        effectively grants access and overrides any
        `Directory`
        restrictions that would otherwise apply.  Use
        `LimitExcept`
        instead, or apply authorization without method restrictions.

> **Note:** Technical Note
      There is actually a
      `<Location>`/`<LocationMatch>`
      sequence performed just before the name translation phase
      (where `Aliases` and `DocumentRoots`
      are used to map URLs to filenames). The results of this
      sequence are completely thrown away after the translation has
      completed.
