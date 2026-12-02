# Apache HTTP Server: Redirecting and Remapping with mod_rewrite

This document supplements the mod_rewrite
reference documentation. It describes
how you can use mod_rewrite to redirect and remap
request. This includes many examples of common uses of mod_rewrite,
including detailed descriptions of how each works.

## From Old to New (internal)

## Forcing HTTPS

## Exempting ACME challenge requests from HTTPS redirect

## Trailing Slash Normalization

## Front Controller / Application Routing

Most modern web frameworks route all requests through a single
  entry point (a "front controller"). The
  `FallbackResource` directive
  handles this more simply and efficiently than
  mod_rewrite. See When NOT to use mod_rewrite
  for the recommended approach.

If you genuinely need mod_rewrite for this (for
  example, to add conditions beyond "file doesn't exist"), see the
  per-directory rewrites
  document for an annotated example that also demonstrates
  `RewriteBase` usage.

## Rewriting From Old to New (external)

## Resource Moved to Another Server

## Backward Compatibility for file extension change

## Canonical Hostnames

## Search for pages in more than one directory

## Canonical URLs

## Moved `DocumentRoot`

## Rewrite query string

## Structured Userdirs

## Redirecting Anchors

## Time-Dependent Rewriting

## On-the-fly Content-Regeneration
