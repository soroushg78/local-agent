================================

# $near (query predicate operator)

## Definition

.. query:: $near

   Specifies a point for which a :term:`geospatial` query returns the
   documents from nearest to farthest. The `$near` operator can
   specify either a :term:`GeoJSON` point or legacy coordinate point.

   `$near` requires a geospatial index:

   - `2dsphere` index if specifying a
     :term:`GeoJSON` point.

   - `2d` index if specifying a point using legacy
     coordinates.

   To specify a :term:`GeoJSON` point, `$near` operator requires
   a `2dsphere` index and has the following
   syntax:

   .. code-block:: javascript

      {
         <location field>: {
           $near: {
             $geometry: {
                type: "Point" ,
                coordinates: [ <longitude> , <latitude> ]
             },
             $maxDistance: <distance in meters>,
             $minDistance: <distance in meters>
           }
         }
      }

   .. include::  /includes/extracts/geospatial-long-lat-values.rst

   When specifying a :term:`GeoJSON` point, you can use the *optional*
   `$minDistance` and `$maxDistance` specifications to
   limit the `$near` results by distance in *meters*:

   - `$minDistance` limits the results to those documents that
     are *at least* the specified distance from the center point.

   - `$maxDistance` limits the results to those documents that
     are *at most* the specified distance from the center point.

   To specify a point using legacy coordinates, `$near` requires
   a `2d` index and has the following syntax:

   .. code-block:: javascript

      {
        $near: [ <x>, <y> ],
        $maxDistance: <distance in radians>
      }

   When specifying a legacy coordinate, you can use the *optional*
   `$maxDistance` specification to limit the `$near`
   results by distance in *radians*. `$maxDistance` limits the
   results to those documents that are *at most* the specified distance
   from the center point.

## Behavior

### Special Indexes Restriction

You cannot combine the |geo-operation| operator, which requires a
special `geospatial index`, with a
query operator or command that requires another special index. For
example you cannot combine |geo-operation| with the `$text`
query.

### Sort Operation

The |geo-operation| operator sorts documents by distance.

- If you use the `~cursor.sort` method in your query,
  MongoDB performs a second sort operation, re-ordering the matching
  documents.  When querying large collections, this can negatively 
  affect query performance.

- If the order of the documents is not important to you, consider
  using the `$geoWithin` operator instead, as it returns 
  unsorted results.

- |geo-operation| is a Match Execution operator and is not
  permitted in aggregation pipelines.

.. |geo-operation| replace:: `$near`

### Validation

Starting in MongoDB 8.0, `$near`, `$nearSphere`, and 
`$geoNear` validate that the type of the specified 
`GeoJSON points` is ``Point``. Any other input 
type returns an error.

### Memory Use

Starting in MongoDB 9.0, MongoDB tracks the memory that
|geo-operation| uses to buffer results and to remove duplicate
records. If the query exceeds the 100 megabyte memory limit for the
stage, MongoDB ends the query and returns an error.

Only queries that match a large number of documents reach the
limit. To reduce the memory that the query requires, specify
``maxDistance`` to restrict the search area. This memory counts
toward the per-operation memory limit. To learn more,
see `operation-memory-limit`.

## Examples

### Query on GeoJSON Data

Consider a collection ``places`` that has a ``2dsphere`` index.

The following example returns documents that are at least ``1000``
meters from and at most ``5000`` meters from the specified GeoJSON
point, sorted from nearest to farthest:

```javascript
db.places.find(
   {
     location:
       { $near :
          {
            $geometry: { type: "Point",  coordinates: [ -73.9667, 40.78 ] },
            $minDistance: 1000,
            $maxDistance: 5000
          }
       }
   }
)
```

### Query on Legacy Coordinates

Consider a collection ``legacy2d`` that has a ``2d`` index.

The following example returns documents that are at most ``0.10``
radians from the specified legacy coordinate pair, sorted from nearest
to farthest:

```javascript
db.legacy2d.find(
   { location : { $near : [ -73.9667, 40.78 ], $maxDistance: 0.10 } }
)
```
