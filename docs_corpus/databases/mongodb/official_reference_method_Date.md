====================================

# Date() and Datetime (mongosh method)

.. method:: Date()

   Returns a date either as a string or as a
   `document-bson-type-date` object. The date can contain a date
   and a time, known as a *datetime*.

   The `BSON specification <http://bsonspec.org/#/specification>`_
   states a ``Date`` object contains the *UTC datetime*. UTC is
   *Coordinated Universal Time*. The UTC datetime stores an unsigned
   64-bit integer value, indicating the number of milliseconds after the
   Unix epoch (January 1st, 1970 at 00:00:00 UTC).

## Compatibility

.. |operator-method| replace:: ``Date()``

You can use |operator-method| for deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

You can specify either of the following formats:

- ``Date()`` returns the current date as a string in
  `~bin.mongosh`.

- ``new Date()`` returns the current date as a
  `document-bson-type-date` object. `~bin.mongosh`
  wraps the `document-bson-type-date` object with the
  ``ISODate`` helper. The ``ISODate`` is in `UTC
  <https://en.wikipedia.org/wiki/Coordinated_Universal_Time>`__.

You can specify a particular date by passing an ISO-8601 date string
with a year within the inclusive range ``0`` through ``9999`` to the
``new Date()`` constructor or the ``ISODate()`` function. These
functions accept the following formats:

- ``new Date("<YYYY-mm-dd>")`` returns the ``ISODate`` with the
  specified date.

- ``new Date("<YYYY-mm-ddTHH:MM:ss.sss>")`` specifies the datetime in
  the client's local timezone and returns the ``ISODate`` with the
  specified datetime in UTC. ``ss.sss`` specifies seconds (``ss``) and
  milliseconds (``.sss``). Milliseconds are set to ``0`` if omitted.

- ``new Date("<YYYY-mm-ddTHH:MM:ss.sssZ>")`` specifies the datetime in
  UTC and returns the ``ISODate`` with the specified datetime in UTC.
  ``ss.sss`` specifies seconds (``ss``) and milliseconds (``.sss``).
  Milliseconds are set to ``0`` if omitted.

- ``new Date(<integer>)`` specifies the datetime as milliseconds
  since the :term:`UNIX epoch <unix epoch>` (Jan 1, 1970), and
  returns the resulting ``ISODate`` instance.

## Behavior

Internally, `document-bson-type-date` objects are stored as a signed
64-bit integer representing the number of milliseconds since the Unix
epoch (Jan 1, 1970).

Not all database operations and drivers support the full 64-bit range.
You may safely work with dates with years within the inclusive range
``0`` through ``9999``.

## Examples

### Use Date in a Query

If no document with the specified ``title`` exists in the ``movies``
collection, the following operation inserts a document with the field
``dateAdded`` set to the current date:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/date/date-set-on-insert.snippet.date-set-on-insert.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/reference/date/date-set-on-insert-output.sh
   :language: javascript
```

.. seealso::

   - `$currentDate`
   - `NOW aggregation variable usage` to
     update with aggregation pipeline 

### Return Date as a String

To return the date as a string, use the ``Date()`` method. For example:

```javascript
var myDateString = Date();
```

### Return Date as ``Date`` Object

`~bin.mongosh` wraps objects of
`document-bson-type-date` type with the ``ISODate`` helper.
However, the objects are `document-bson-type-date` types.

The following example uses ``new Date()`` to return
a `document-bson-type-date` object with the specified UTC datetime:

```javascript
var myDate = new Date("2016-05-18T16:00:00Z");
```

.. seealso::

   - `BSON Date`
   - `mongo Shell Date`

### Insert and Return ``ISODate`` Objects

You can specify dates as ``ISODate`` objects.

The following example inserts documents with ``ISODate`` objects in
the ``released`` field into the ``movies`` collection in the
``sample_mflix`` database:

code-examples/tested/command-line/mongosh/reference/date/isodate-insert.snippet.isodate-insert.js
   :language: javascript
   :copyable: true
   :category: usage example

The following example returns documents where the ``released`` date is
less than the ``ISODate`` specified in the `$lt` operator:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/reference/date/isodate-find.snippet.isodate-find.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/reference/date/isodate-find-output.sh
   :language: javascript
```
