.. _server-side-javascript:

# Server-side JavaScript

> **Note:** 

   `Map-reduce` is deprecated starting in MongoDB 5.0.

MongoDB provides the following operators that perform server-side
execution of JavaScript code:

- `$where` operator that evaluates a JavaScript expression or a
  function in order to query for documents.

- :group:`$accumulator` and `$function` aggregation
  operations that allows users to define custom aggregation expressions.

.. _running-js-scripts-in-mongo-on-mongod-host:

## Run .js files with the MongoDB Shell

You can specify a JavaScript (``.js``) file to `~bin.mongosh`
to execute the file on the server. This is a good technique
for performing batch administrative work. When you run
`~bin.mongosh` on the server, connecting via the localhost
interface, the connection is fast with low latency.

.. _disable-server-side-js:

## Disable Server-Side JavaScript

To disable all server-side execution of JavaScript for
`~bin.mongod` or `~bin.mongos`, you can either:

- Pass the ``--noscripting`` option on the command line. See
  :option:`mongod --noscripting` and
  :option:`mongos --noscripting`.

- Set :setting:`security.javascriptEnabled` to false in the
  configuration file.

## Behavior

### JavaScript in MongoDB

Although server-side methods use JavaScript, most interactions with
MongoDB do not use JavaScript but instead use an :driver:`idiomatic
driver </>` in the language of the interacting application.

### Concurrency

Refer to the individual method or operator documentation for any
concurrency information. See also the :ref:`concurrency table
<faq-concurrency-operations-locks>`.

### Unsupported Array and String Functions

MongoDB 6.0 upgrades the internal JavaScript engine used for
`server-side JavaScript`,
:group:`$accumulator`, `$function`, and `$where`
expressions and from MozJS-60 to MozJS-91. Several deprecated,
non-standard array and string functions that existed in MozJS-60 are
removed in MozJS-91.

### Unavailable on ppc64le

Starting in MongoDB 9.0, server-side JavaScript is not available on the
``ppc64le`` architecture. The `~bin.mongod` and
`~bin.mongos` binaries for ``ppc64le`` do not include a
JavaScript engine. As a result, `$where`, :group:`$accumulator`,
`$function`, and `map-reduce` operations
fail on that architecture. You cannot enable server-side JavaScript on
``ppc64le`` with a configuration file setting or a command-line option.

To run these operations, use a deployment on an architecture that
includes a JavaScript engine. You can also rewrite the operations to
use `aggregation pipeline` stages and
operators that do not require server-side JavaScript.

### Date Operations Use UTC

Starting in MongoDB 9.0, server-side JavaScript evaluates local
``Date`` operations in UTC, regardless of the `~bin.mongod`
host time zone. Local getters such as ``Date.prototype.getHours()``,
local constructors and setters, and operations that convert a date to
a string all use UTC. The stored BSON date value is unchanged, as are
``Date.prototype.getTime()``, ``Date.prototype.toISOString()``, and
the ``getUTC*()`` methods.

To evaluate dates in a named time zone, use an aggregation date
operator such as `$hour` with an explicit ``timezone``
argument. Avoid local ``Date`` methods in JavaScript. For upgrade
guidance, see `9.0-compatibility`.

### SELinux Considerations

If you use SELinux, any MongoDB operation that requires server-side
JavaScript results in a segfault error. To disable execution of
server-side JavaScript, see `disable-server-side-js`.
