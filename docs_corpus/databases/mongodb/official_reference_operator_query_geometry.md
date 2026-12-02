====================================

# $geometry (query predicate operator)

.. query:: $geometry

   The `$geometry` operator specifies a :term:`GeoJSON` geometry
   for use with the following geospatial query operators:
   `$geoWithin`, `$geoIntersects`, `$near`, and
   `$nearSphere`. `$geometry` uses ``EPSG:4326`` as the
   default coordinate reference system (CRS).

   To specify GeoJSON objects with the default CRS, use the following
   prototype for `$geometry`:

   .. code-block:: javascript

      $geometry: {
         type: "<GeoJSON object type>",
         coordinates: [ <coordinates> ]
      }

   To specify a single-ringed GeoJSON :ref:`polygon
   <geojson-polygon>` with a custom MongoDB CRS, use the following
   prototype (available only for `$geoWithin` and
   `$geoIntersects`):

   .. code-block:: javascript

      $geometry: {
         type: "Polygon",
         coordinates: [ <coordinates> ],
         crs: {
            type: "name",
            properties: { name: "urn:x-mongodb:crs:strictwinding:EPSG:4326" }
         }
      }

   The custom MongoDB coordinate reference system has a strict
   counter-clockwise winding order.

   .. include::  /includes/extracts/geospatial-long-lat-values.rst
