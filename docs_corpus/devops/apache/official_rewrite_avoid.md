# Apache HTTP Server: When not to use mod_rewrite

This document supplements the mod_rewrite
reference documentation. It describes
perhaps one of the most important concepts about mod_rewrite - namely,
when to avoid using it.

mod_rewrite should be considered a last resort, when other
alternatives are found wanting. Using it when there are simpler
alternatives leads to configurations which are confusing, fragile, and
hard to maintain. Understanding what other alternatives are available is
a very important step towards mod_rewrite mastery.

Note that many of these examples won't work unchanged in your
particular server configuration, so it's important that you understand
them, rather than merely cutting and pasting the examples into your
configuration.

The most common situation in which mod_rewrite is
the right tool is when the very best solution requires access to the
server configuration files, and you don't have that access. Some
configuration directives are only available in the server configuration
file. So if you are in a hosting situation where you only have .htaccess
files to work with, you may need to resort to
mod_rewrite.

## Simple Redirection

mod_alias provides the `Redirect` and `RedirectMatch` directives, which provide a
means to redirect one URL to another. This kind of simple redirection of
one URL, or a class of URLs, to somewhere else, should be accomplished
using these directives rather than `RewriteRule`. `RedirectMatch`
allows you to include a regular expression in your redirection criteria,
providing many of the benefits of using `RewriteRule`.

A common use for `RewriteRule` is to redirect an entire
class of URLs. For example, all URLs in the `/one` directory
must be redirected to `http://one.example.com/`, or perhaps
all `http` requests must be redirected to
`https`.

These situations are better handled by the `Redirect`
directive. Remember that `Redirect` preserves path
information. That is to say, a redirect for a URL `/one` will
also redirect all URLs under that, such as `/one/two.html`
and `/one/three/four.html`.

To redirect URLs under `/one` to
`http://one.example.com`, do the following:

To redirect one hostname to another, for example
`example.com` to `www.example.com`, see the
Canonical Hostnames
recipe.

To redirect `http` URLs to `https`, a
`Redirect` in a dedicated
HTTP virtual host is the cleanest approach. See the
Forcing HTTPS recipe for
the recommended configuration and the
mod_rewrite alternative for `.htaccess`
use.

> **Note:** Processing order
    If you do mix `Redirect`
    and `RewriteRule` in the
    same context, be aware that their execution order depends on where
    they appear. In server/virtual-host context,
    mod_rewrite runs first; in per-directory context
    (`.htaccess`), mod_alias runs first. See
    Module Processing Order for
    details.

## URL Aliasing

The `Alias` directive
provides mapping from a URL-path to a directory - usually a directory outside
of your `DocumentRoot`. Although it
is possible to perform this mapping with mod_rewrite,
`Alias` is the preferred method, for
reasons of simplicity and performance.

```apacheconf
Using Alias

```apacheconf
Alias "/cats" "/var/www/virtualhosts/felines/htdocs"
```
```

The use of mod_rewrite to perform this mapping may be
appropriate when you do not have access to the server configuration
files. Alias may only be used in server or virtualhost context, and not
in a `.htaccess` file.

Symbolic links would be another way to accomplish the same thing, if
you have `Options FollowSymLinks` enabled on your
server.

## Simple Proxying

`RewriteRule` provides the [P] flag to pass rewritten URIs through
mod_proxy.

However, in many cases, when there is no actual pattern matching
needed, as in the example shown above, the `ProxyPass` directive is a better choice.
The example here could be rendered as:

Note that whether you use `RewriteRule` or `ProxyPass`, you'll still need to use the
`ProxyPassReverse` directive to
catch redirects issued from the back-end server:

You may need to use `RewriteRule` instead when there are
other `RewriteRule`s in effect in the same scope, as a
`RewriteRule` will usually take effect before a
`ProxyPass`, and so may preempt what you're trying to
accomplish.

One case where `RewriteRule`
is genuinely useful for proxying is when you want to proxy requests only
for content that doesn't exist locally - for example, during a migration
from one server to another:

In this example, requests for resources that haven't been migrated
yet are transparently proxied to the old server. As content is migrated,
the local files take precedence. Remember to always include a
`ProxyPassReverse` directive to
ensure that any redirects issued by the backend are correctly passed on
to the client.

## Environment Variable Testing

mod_rewrite is frequently used to take a particular
action based on the presence or absence of a particular environment
variable or request header. This can be done more efficiently using the
`If` directive.

Consider, for example, the common scenario where
`RewriteRule` is used to enforce a canonical
hostname, such as `www.example.com` instead of
`example.com`. This can be done using the `If` directive, as shown here:

This technique can be used to take actions based on any request
header, response header, or environment variable, replacing
mod_rewrite in many common scenarios.

See especially the expression evaluation
documentation for a overview of what types of expressions you can
use in `If` sections,
and in certain other directives.

## Front Controller / Resource Routing

A very common use of mod_rewrite is to route all
requests for non-existent resources to a single front controller script
(e.g. `index.php`). This is the basis of most modern web
framework routing.

The typical mod_rewrite approach is:

This can be accomplished far more simply with the
`FallbackResource` directive:

`FallbackResource` does the
same thing - requests for existing files and directories are served
normally, while everything else is routed to the specified resource -
but without the overhead and complexity of the rewrite engine. It works
in both server configuration and `.htaccess` context.

To disable a `FallbackResource` set in a parent
directory:

## Conditional Configuration with Expressions

Many uses of `RewriteCond`
can be replaced by the
`If` directive, which
supports a rich expression syntax and
integrates cleanly with other Apache directives.

Redirect based on a query string parameter:

Restrict access by request method:

Block requests missing a Host header (HTTP/1.0 clients):

See the expression evaluation
documentation for the full syntax available in
`If` blocks.

## Forbidding Image Hotlinking

## Blocking of Robots

## Denying Hosts in a Reject List

## Virtual Hosting

Although it is possible to handle virtual hosts
with mod_rewrite, it is seldom the right way. Creating individual
`VirtualHost` blocks is
almost always the right way to go. In the
event that you have an enormous number of virtual hosts, consider using
mod_vhost_alias to create these hosts automatically.

Modules such as mod_macro are
also useful for creating a large number of virtual hosts dynamically.

Using mod_rewrite for virtual host creation may be
appropriate if you are using a hosting service that does not provide
you access to the server configuration files, and you are therefore
restricted to configuration using `.htaccess` files.

See the virtual hosts with mod_rewrite
document for more details on how you might accomplish this if it still
seems like the right approach.

## Load Balancing
