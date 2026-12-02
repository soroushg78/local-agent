# Apache HTTP Server: Dynamic mass virtual hosts with mod_rewrite

This document supplements the mod_rewrite
reference documentation. It describes
how you can use mod_rewrite to create dynamically
configured virtual hosts.

mod_rewrite is usually not the best way to configure
virtual hosts. You should first consider the alternatives before resorting to
mod_rewrite. See also the "how to avoid
mod_rewrite document.

## Virtual Hosts For Arbitrary Hostnames

## Dynamic
    Virtual Hosts Using mod_rewrite

This extract from `httpd.conf` does the same
    thing as the first example. The first
    half is very similar to the corresponding part above, except for
    some changes, required for backward compatibility and to make the
    mod_rewrite part work properly; the second half
    configures mod_rewrite to do the actual work.

Because mod_rewrite runs before other URI translation
    modules (e.g., mod_alias), mod_rewrite must
    be told to explicitly ignore any URLs that would have been handled
    by those modules. And, because these rules would otherwise bypass
    any `ScriptAlias` directives, we must have
    mod_rewrite explicitly enact those mappings.

## Using a Separate Virtual Host Configuration File

This arrangement uses more advanced mod_rewrite
    features to work out the translation from virtual host to document
    root, from a separate configuration file. This provides more
    flexibility, but requires more complicated configuration.

The `vhost.map` file should look something like
    this:

```apacheconf
customer-1.example.com  /www/customers/1
customer-2.example.com  /www/customers/2
# ...
customer-N.example.com  /www/customers/N
```

The `httpd.conf` should contain the following:
