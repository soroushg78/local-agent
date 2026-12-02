# Apache HTTP Server: Upgrading to 2.4 from 2.2

In order to assist folks upgrading, we maintain a document
  describing information critical to existing Apache HTTP Server users. These
  are intended to be brief notes, and you should be able to find
  more information in either the New Features document, or in
  the `src/CHANGES` file.  Application and module developers
  can find a summary of API changes in the API updates overview.

  This document describes changes in server behavior that might
  require you to change your configuration or how you use the server
  in order to continue using 2.4 as you are currently using 2.2.
  To take advantage of new features in 2.4, see the New Features
  document.

  This document describes only the changes from 2.2 to 2.4.  If you
  are upgrading from version 2.0, you should also consult the 2.0 to 2.2
  upgrading document.

## Compile-Time Configuration Changes

The compilation process is very similar to the one used in
    version 2.2.  Your old `configure` command line (as
    found in `build/config.nice` in the installed server
    directory) can be used in most cases.  There are some changes in
    the default settings.  Some details of changes:

- These modules have been removed: mod_authn_default,
      mod_authz_default, mod_mem_cache.  If you were using
      mod_mem_cache in 2.2, look at mod_cache_disk in
      2.4.
- All load balancing implementations have been moved to
      individual, self-contained mod_proxy submodules, e.g.
      mod_lbmethod_bybusyness.  You might need
      to build and load any of these that your configuration
      uses.
- Platform support has been removed for BeOS, TPF, and
      even older platforms such as A/UX, Next, and Tandem.  These were
      believed to be broken anyway.
- configure: dynamic modules (DSO) are built by default
- configure: By default, only a basic set of modules is loaded. The
      other `LoadModule` directives are commented
      out in the configuration file.
- configure: the "most" module set gets built by default
- configure: the "reallyall" module set adds developer modules
      to the "all" set

## Run-Time Configuration Changes

There have been significant changes in authorization configuration,
    and other minor configuration changes, that could require changes to your 2.2
    configuration files before using them for 2.4.

## Misc Changes

- mod_autoindex: will now extract titles and
      display descriptions for .xhtml files, which were previously
      ignored.
- mod_ssl: The default format of the `*_DN`
      variables has changed. The old format can still be used with the new
      `LegacyDNStringFormat` argument to `SSLOptions`. The SSLv2 protocol is
      no longer supported. `SSLProxyCheckPeerCN` and `SSLProxyCheckPeerExpire` now default to On, causing proxy requests to HTTPS hosts
	  with bad or outdated certificates to fail with a 502 status code (Bad
	  gateway)
- `htpasswd` now uses MD5 hash by default on
      all platforms.
- The `NameVirtualHost`
      directive no longer has any effect, other than to emit a
      warning.  Any address/port combination appearing in multiple
      virtual hosts is implicitly treated as a name-based virtual host.
- mod_deflate will now skip compression if it knows
      that the size overhead added by the compression is larger than the data
      to be compressed.
- Multi-language error documents from 2.2.x may not work unless
      they are adjusted to the new syntax of mod_include's
      `#if expr=` element or the directive
      `SSILegacyExprParser` is
      enabled for the directory containing the error documents.
- The functionality provided by `mod_authn_alias`
      in previous versions (i.e., the `AuthnProviderAlias` directive)
      has been moved into mod_authn_core.
- mod_cgid uses the servers `Timeout` to limit the length of time to wait for CGI output.
      This timeout can be overridden with `CGIDScriptTImeout`.
- mod_include's `<set>` tag no 
      longer performs entity decoding on the value being set.

## Third Party Modules

All modules must be recompiled for 2.4 before being loaded.

Many third-party modules designed for version 2.2 will
    otherwise work unchanged with the Apache HTTP Server version 2.4.
    Some will require changes; see the API
    update overview.

## Common problems when upgrading

- Startup errors:
    
      `Invalid command 'User', perhaps misspelled or defined by a module not included in the server configuration` - load module mod_unixd
      `Invalid command 'Require', perhaps misspelled or defined by a module not included in the server configuration`, or
`Invalid command 'Order', perhaps misspelled or defined by a module not included in the server configuration`
 - load module mod_access_compat, or update configuration to 2.4 authorization directives.
      `Ignoring deprecated use of DefaultType in line NN of /path/to/httpd.conf` - remove `DefaultType`
      and replace with other configuration settings.
      `Invalid command 'AddOutputFilterByType', perhaps misspelled
      or defined by a module not included in the server configuration` - `AddOutputFilterByType`
      has moved from the core to mod_filter, which must be loaded.
- Errors serving requests:
    
      `configuration error:  couldn't check user: /path` -
      load module mod_authn_core.
      `.htaccess` files aren't being processed - Check for an
      appropriate `AllowOverride` directive;
      the default changed to `None` in 2.4.
