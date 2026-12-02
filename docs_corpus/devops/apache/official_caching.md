# Apache HTTP Server: Caching Guide

This document supplements the mod_cache,
    mod_cache_disk, mod_file_cache and htcacheclean reference documentation.
    It describes how to use the Apache HTTP Server's caching features to accelerate web and
    proxy serving, while avoiding common problems and misconfigurations.

## Introduction

The Apache HTTP server offers a range of caching features that
    are designed to improve the performance of the server in various
    ways.

To get the most from this document, you should be familiar with
    the basics of HTTP, and have read the Users' Guides to
    Mapping URLs to the Filesystem and
    Content negotiation.

## Three-state RFC2616 HTTP caching

The HTTP protocol contains built in support for an in-line caching
    mechanism
    2616, and the
    mod_cache module can be used to take advantage of
    this.

Unlike a simple two state key/value cache where the content
    disappears completely when no longer fresh, an HTTP cache includes
    a mechanism to retain stale content, and to ask the origin server
    whether this stale content has changed and if not, make it fresh
    again.

An entry in an HTTP cache exists in one of three states:

Full details of how HTTP caching works can be found in
    2616.

## Cache Setup Examples

## General Two-state Key/Value Shared Object Caching

The Apache HTTP server offers a low level shared object cache for
    caching information such as SSL sessions, or authentication credentials,
    within the socache interface.

Additional modules are provided for each implementation, offering the
    following backends:

## Specialized File Caching

On platforms where a filesystem might be slow, or where file
    handles are expensive, the option exists to pre-load files into
    memory on startup.

On systems where opening files is slow, the option exists to
    open the file on startup and cache the file handle. These
    options can help on systems where access to static files is
    slow.

## Security Considerations
