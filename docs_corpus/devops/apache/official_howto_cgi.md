# Apache HTTP Server: Apache HTTP Server Tutorial: Dynamic Content with CGI

## Introduction

The CGI (Common Gateway Interface) defines a way for a web
    server to interact with external content-generating programs,
    which are often referred to as CGI programs or CGI scripts. It
    is a simple way to put dynamic content on
    your web site, using whatever programming language you're most
    familiar with. This document will be an introduction to setting
    up CGI on your httpd web server, and getting started writing
    CGI programs.

## Configuring httpd to permit CGI

Your httpd configuration must permit CGI execution before
    CGI programs will work. Several ways to do this are described
    below.

CGI support is provided by two modules:
    mod_cgid and mod_cgi.
    mod_cgid uses a dedicated external daemon to manage
    CGI processes and is required when httpd runs a threaded MPM (such as
    event or worker).
    mod_cgi runs CGI programs directly from within the
    server process and is used with non-threaded MPMs like
    prefork, or on Windows. From a configuration
    standpoint they are interchangeable — the directives are the same.
    See the mod_cgi and mod_cgid
    reference pages for implementation details.

> **Note:** If httpd has been built with shared module
    support, you need to ensure that the appropriate module is loaded. In your
    `httpd.conf` you need to make sure the
    `LoadModule`
    directive has not been commented out. For a threaded MPM:

```apacheconf
```apacheconf
LoadModule cgid_module modules/mod_cgid.so
```
```

     For Windows, or a non-threaded MPM like prefork:

```apacheconf
```apacheconf
LoadModule cgi_module modules/mod_cgi.so
```
```

## Writing a CGI program

CGI programming differs from regular programming in two
    ways.

First, all output from your CGI program must be preceded by
    a MIME-type header. This is HTTP header that tells the client
    what sort of content it is receiving. Most of the time, this
    will look like:

```apacheconf
Content-type: text/html
```

Secondly, your output needs to be in HTML, or some other
    format that a browser will be able to display. Most of the
    time, this will be HTML, but occasionally you might write a CGI
    program that outputs a GIF image, or other non-HTML
    content.

Apart from those two things, writing a CGI program will look
    a lot like any other program that you might write.

## But it's still not working!

Four basic things may appear in your browser when you try to
    access your CGI program from the web:

## What's going on behind the scenes?

As you become more advanced in CGI programming, it will
    become useful to understand more about what's happening behind
    the scenes. Specifically, how the browser and server
    communicate with one another. Because although it's all very
    well to write a program that prints "Hello, World.", it's not
    particularly useful.

## CGI modules/libraries

When you write CGI programs, you should consider using a
    code library, or module, to do most of the grunt work for you.
    This leads to fewer errors, and faster development.

If you're writing CGI programs in Python, the standard
    library's `cgi` module (deprecated in Python 3.11,
    removed in 3.13) handled form parsing. For current Python
    versions, use the `urllib.parse` module to parse
    query strings and form data. For more complex applications,
    consider a lightweight WSGI framework, though that moves
    beyond the scope of traditional CGI.

## For more information

The current CGI specification is available in the
    Common Gateway Interface RFC (3875).

When you post a question about a CGI problem that you're
    having, whether to a mailing list, or to a newsgroup, make sure
    you provide enough information about what happened, what you
    expected to happen, and how what actually happened was
    different, what server you're running, what language your CGI
    program was in, and, if possible, the offending code. This will
    make finding your problem much simpler.

> **Note:** Questions about CGI problems should **never**
    be posted to the httpd bug database unless you are sure you
    have found a problem in the httpd source code.
