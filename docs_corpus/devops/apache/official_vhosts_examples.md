# Apache HTTP Server: VirtualHost Examples

This document attempts to answer the commonly-asked questions about
    setting up virtual hosts. These scenarios are those involving multiple
    web sites running on a single server, via name-based or IP-based virtual hosts.
    

    Context noteVirtual hosts must be specified in 
    global scope.  Third-party distributions of the server may use an
    alternate initial configuration file or multiple configuration files
    that all accept directives with global scope.  These distributions may
    also suggest a convention for specifying virtual hosts in their own individual
    files included into the global configuration via the
    `Include` directive. Further details
    may be provided in a third-party README, such as 
    /usr/share/doc/apache2/README.Debian.gz on Debian and Ubuntu based 
    distributions.

## Running several name-based web
    sites on a single IP address.

Your server has multiple hostnames that resolve to a single address,
    and you want to respond differently for `www.example.com`
    and `www.example.org`.

> **Note:** NoteCreating virtual
          host configurations on your Apache server does not magically
          cause DNS entries to be created for those host names. You
          **must** have the names in DNS, resolving to your IP
          address, or nobody else will be able to see your web site. You
          can put entries in your `hosts` file for local
          testing, but that will work only from the machine with those
          `hosts` entries.

The asterisks match all addresses, so the main server serves no
    requests. Due to the fact that the virtual host with
    `ServerName www.example.com` is first
    in the configuration file, it has the highest priority and can be seen
    as the default or primary server. That means
    that if a request is received that does not match one of the specified
    `ServerName` directives, it will be served by this first
    `VirtualHost`.

The above configuration is what you will want to use in almost
    all name-based virtual hosting situations. The only thing that this
    configuration will not work for, in fact, is when you are serving
    different content based on differing IP addresses or ports.

> **Note:** Note

           You may replace `*` with a specific IP address
           on the system.  Such virtual hosts will only be used for
           HTTP requests received on connection to the specified IP
           address.

           However, it is additionally useful to use `*`
           on systems where the IP address is not predictable - for
           example if you have a dynamic IP address with your ISP, and
           you are using some variety of dynamic DNS solution. Since
           `*` matches any IP address, this configuration
           would work without changes whenever your IP address
           changes.

## Name-based hosts on more than one
    IP address.

> **Note:** Note
      Any of the techniques discussed here can be extended to any
      number of IP addresses.

The server has two IP addresses. On one (`172.20.30.40`), we
    will serve the "main" server, `server.example.com` and on the
    other (`172.20.30.50`), we will serve two or more virtual hosts.

Any request to an address other than `172.20.30.50` will be
    served from the main server. A request to `172.20.30.50` with an
    unknown hostname, or no `Host:` header, will be served from
    `www.example.com`.

## Serving the same content on
    different IP addresses (such as an internal and external
    address).

The server machine has two IP addresses (`192.168.1.1`
    and `172.20.30.40`). The machine is sitting between an
    internal (intranet) network and an external (internet) network. Outside
    of the network, the name `server.example.com` resolves to
    the external address (`172.20.30.40`), but inside the
    network, that same name resolves to the internal address
    (`192.168.1.1`).

The server can be made to respond to internal and external requests
    with the same content, with just one `VirtualHost` section.

Now requests from both networks will be served from the same
    `VirtualHost`.

> **Note:** Note:On the internal
          network, one can just use the name `server` rather
          than the fully qualified host name
          `server.example.com`.

          Note also that, in the above example, you can replace the list
          of IP addresses with `*`, which will cause the server to
          respond the same on all addresses.

## Running different sites on different
    ports.

You have multiple domains going to the same IP and also want to
    serve multiple ports.  The example below illustrates that the name-matching
    takes place after the best matching IP address and port combination
    is determined.

## IP-based virtual hosting

The server has two IP addresses (`172.20.30.40` and
    `172.20.30.50`) which resolve to the names
    `www.example.com` and `www.example.org`
    respectively.

Requests for any address not specified in one of the
    `<VirtualHost>` directives (such as
    `localhost`, for example) will go to the main server, if
    there is one.

## Mixed port-based and ip-based virtual
  hosts

The server machine has two IP addresses (`172.20.30.40` and
    `172.20.30.50`) which resolve to the names
    `www.example.com` and `www.example.org`
    respectively. In each case, we want to run hosts on ports 80 and
    8080.

## Mixed name-based and IP-based
    vhosts

Any address mentioned in the argument to a virtualhost that never
    appears in another virtual host is a strictly IP-based virtual host.

## Using `Virtual_host` and
    mod_proxy together

The following example allows a front-end machine to proxy a
    virtual host through to a server running on another machine. In the
    example, a virtual host of the same name is configured on a machine
    at `192.168.111.2`. The `ProxyPreserveHost
    On` directive is used so that the desired hostname is
    passed through, in case we are proxying multiple hostnames to a
    single machine.

## Using `_default_`
    vhosts

## Migrating a name-based vhost to an
    IP-based vhost

The name-based vhost with the hostname
    `www.example.org` (from our name-based example, setup 2) should get its own IP
    address. To avoid problems with name servers or proxies who cached the
    old IP address for the name-based vhost we want to provide both
    variants during a migration phase.

The solution is easy, because we can simply add the new IP address
    (`172.20.30.50`) to the `VirtualHost`
    directive.

The vhost can now be accessed through the new address (as an
    IP-based vhost) and through the old address (as a name-based
    vhost).

## Using the `ServerPath`
  directive

We have a server with two name-based vhosts. In order to match the
    correct virtual host a client must send the correct `Host:`
    header. Old HTTP/1.0 clients do not send such a header and Apache has
    no clue what vhost the client tried to reach (and serves the request
    from the primary vhost). To provide as much backward compatibility as
    possible we create a primary vhost which returns a single page
    containing links with an URL prefix to the name-based virtual
    hosts.

Due to the `ServerPath`
    directive a request to the URL
    `http://www.sub1.domain.tld/sub1/` is **always** served
    from the sub1-vhost. A request to the URL
    `http://www.sub1.domain.tld/` is only
    served from the sub1-vhost if the client sent a correct
    `Host:` header. If no `Host:` header is sent the
    client gets the information page from the primary host.

Please note that there is one oddity: A request to
    `http://www.sub2.domain.tld/sub1/` is also served from the
    sub1-vhost if the client sent no `Host:` header.

The `RewriteRule` directives
    are used to make sure that a client which sent a correct
    `Host:` header can use both URL variants, **i.e.**,
    with or without URL prefix.
