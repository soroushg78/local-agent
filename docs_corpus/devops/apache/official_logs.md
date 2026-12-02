# Apache HTTP Server: Log Files

In order to effectively manage a web server, it is necessary
    to get feedback about the activity and performance of the
    server as well as any problems that may be occurring. The Apache HTTP Server
    provides very comprehensive and flexible logging
    capabilities. This document describes how to configure its
    logging capabilities, and how to understand what the logs
    contain.

## Overview

The Apache HTTP Server provides a variety of different mechanisms for
  logging everything that happens on your server, from the initial
  request, through the URL mapping process, to the final resolution of
  the connection, including any errors that may have occurred in the
  process. In addition to this, third-party modules may provide logging
  capabilities, or inject entries into the existing log files, and
  applications such as CGI programs, or PHP scripts, or other handlers,
  may send messages to the server error log.

In this document we discuss the logging modules that are a standard
  part of the http server.

## Security Warning

Anyone who can write to the directory where Apache httpd is
    writing a log file can almost certainly gain access to the uid
    that the server is started as, which is normally root. Do
    **NOT** give people write access to the directory the logs
    are stored in without being aware of the consequences; see the
    security tips document
    for details.

In addition, log files may contain information supplied
    directly by the client, without escaping. Therefore, it is
    possible for malicious clients to insert control-characters in
    the log files, so care must be taken in dealing with raw
    logs.

## Error Log

The server error log, whose name and location is set by the
    `ErrorLog` directive, is the
    most important log file. This is the place where Apache httpd
    will send diagnostic information and record any errors that it
    encounters in processing requests. It is the first place to
    look when a problem occurs with starting the server or with the
    operation of the server, since it will often contain details of
    what went wrong and how to fix it.

The error log is usually written to a file (typically
    `error_log` on Unix systems and
    `error.log` on Windows and OS/2). On Unix systems it
    is also possible to have the server send errors to
    `syslog` or pipe them to a
    program.

The format of the error log is defined by the `ErrorLogFormat` directive, with which you
    can customize what values are logged. A default is format defined
    if you don't specify one. A typical log message follows:

```apacheconf
[Fri Sep 09 10:42:29.902022 2011] [core:error] [pid 35708:tid 4328636416]
    [client 72.15.99.187] AH00124: Request exceeded the limit of 10 internal redirects due to probable configuration error
```

The first item in the log entry is the date and time of the
    message. The next is the module producing the message (core, in this
    case) and the severity level of that message. This is followed by
    the process ID and, if appropriate, the thread ID, of the process
    that experienced the condition. Next, we have the client address
    that made the request. And finally is the detailed error message.

> **Note:** Note that some messages that were previously logged at
    `error` level have been downgraded to `info`
    level in httpd 2.4. For example, "File does not exist" messages
    for 404 responses are logged at `info` level and will
    not appear in the error log with the default
    `LogLevel` of `warn`.
    To restore the previous behavior, use
    `LogLevel warn core:info`.

A very wide variety of different messages can appear in the
    error log. Most look similar to the example above. The error
    log will also contain debugging output from CGI scripts. Any
    information written to `stderr` by a CGI script will
    be copied directly to the error log.

Putting a `%L` token in both the error log and the access
    log will produce a log entry ID with which you can correlate the entry
    in the error log with the entry in the access log. If
    mod_unique_id is loaded, its unique request ID will be
    used as the log entry ID, too.

During testing, it is often useful to continuously monitor
    the error log for any problems. On Unix systems, you can
    accomplish this using:

```apacheconf
tail -f error_log
```

## Per-module logging

The `LogLevel` directive
    allows you to specify a log severity level on a per-module basis. In
    this way, if you are troubleshooting a problem with just one
    particular module, you can turn up its logging volume without also
    getting the details of other modules that you're not interested in.
    This is particularly useful for modules such as
    mod_proxy or mod_rewrite where you
    want to know details about what it's trying to do.

Do this by specifying the name of the module in your
    `LogLevel` directive:

```apacheconf
```apacheconf
LogLevel info rewrite:trace5
```
```

This sets the main `LogLevel` to info, but
    turns it up to `trace5` for
    mod_rewrite.

> **Note:** This replaces the per-module logging directives, such as
    `RewriteLog`, that were present in earlier versions of
    the server.

## Access Log

The server access log records all requests processed by the
    server. The location and content of the access log are
    controlled by the `CustomLog`
    directive. The `LogFormat`
    directive can be used to simplify the selection of
    the contents of the logs. This section describes how to configure the server
    to record information in the access log.

Storing the information in the access log is only
    the start of log management. The next step is to analyze this
    information to produce useful statistics. Log analysis in
    general is beyond the scope of this document, and not really
    part of the job of the web server itself.

Various versions of Apache httpd have used other modules and
    directives to control access logging, including
    mod_log_referer, mod_log_agent, and the
    `TransferLog` directive. The `CustomLog` directive now subsumes
    the functionality of all the older directives.

The format of the access log is highly configurable. The format
    is specified using a format string that looks much like a C-style
    printf(1) format string. Some examples are presented in the next
    sections. For a complete list of the possible contents of the
    format string, see the mod_log_config format strings.

## Log Rotation

On even a moderately busy server, log files grow quickly —
    the access log typically grows 1 MB or more per 10,000 requests.
    Without rotation, logs consume disk space indefinitely and become
    unwieldy to analyze. You should set up automatic log rotation from
    the start.

## Piped Logs

httpd can write error and access log files through a pipe to
    another process, rather than directly to a file. To use a piped
    log, replace the filename with the pipe character
    "`|`", followed by the command that should receive
    log entries on its standard input:

```apacheconf
```apacheconf
CustomLog "|/usr/local/apache/bin/rotatelogs /var/log/httpd/access_log 86400" combined
```
```

httpd starts the piped-log process at server startup and
    restarts it automatically if it crashes (this is sometimes called
    "reliable piped logging"). The quotes enclose the entire piped
    command — this syntax works for both
    `CustomLog` and
    `ErrorLog`.

Piped log processes are spawned by the parent httpd process and
    inherit its userid. This typically means they run as root, so keep
    piped log programs simple and secure.

By default the piped log process is spawned directly, without
    invoking a shell. Use "`|$`" instead of
    "`|`" to spawn via a shell (usually
    `/bin/sh -c`):

```apacheconf
```apacheconf
CustomLog "|$/usr/local/apache/bin/rotatelogs /var/log/httpd/access_log 86400" combined
```
```

The shell variant is occasionally needed if your piped command
    uses shell features like globbing or variable expansion. For most
    cases, the direct (non-shell) invocation is preferred.

> **Note:** Windows note
    Note that on Windows, you may run into problems when running many piped
    logger processes, especially when HTTPD is running as a service. This is
    caused by running out of desktop heap space. The desktop heap space given
    to each service is specified by the third argument to the
    `SharedSection` parameter in the
    HKEY_LOCAL_MACHINE\System\CurrentControlSet\Control\SessionManager\SubSystems\Windows
    registry value. **Change this value with care**; the normal
    caveats for changing the Windows registry apply, but you might also exhaust
    the desktop heap pool if the number is adjusted too high.

## Virtual Hosts

When running a server with many virtual
    hosts, there are several options for dealing with log
    files. First, it is possible to use logs exactly as in a
    single-host server. Simply by placing the logging directives
    outside the `VirtualHost` sections in the
    main server context, it is possible to log all requests in the
    same access log and error log. This technique does not allow
    for easy collection of statistics on individual virtual
    hosts.

If `CustomLog`
    or `ErrorLog`
    directives are placed inside a
    `VirtualHost`
    section, all requests or errors for that virtual host will be
    logged only to the specified file. Any virtual host which does
    not have logging directives will still have its requests sent
    to the main server logs. This technique is very useful for a
    small number of virtual hosts, but if the number of hosts is
    very large, it can be complicated to manage. In addition, it
    can often create problems with insufficient file
    descriptors.

For the access log, there is a very good compromise. By
    adding information on the virtual host to the log format
    string, it is possible to log all hosts to the same log, and
    later split the log into individual files. For example,
    consider the following directives.

```apacheconf
```apacheconf
LogFormat "%v %p %h %l %u %t \"%r\" %>s %b" commonvhost
CustomLog "logs/access_log" commonvhost
```
```

The `%v` is used to log the name of the virtual
    host that is serving the request. Then a program like split-logfile can be used to
    post-process the access log in order to split it into one file
    per virtual host.

## Other Log Files
