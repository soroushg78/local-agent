============================

# $densify (aggregation stage)

## Definition

.. pipeline:: $densify

   .. versionadded:: 5.1

   .. include:: /includes/fact-densify-description.rst

   You can use `$densify` to:

   - Fill gaps in time series data.
   - Add missing values between groups of data.
   - Populate your data with a specified range of values.

## Syntax

The `$densify` stage has this syntax:

```none
{
   $densify: {
      field: <fieldName>,
      partitionByFields: [ <field 1>, <field 2> ... <field n> ],
      range: {
         step: <number>,
         unit: <time unit>,
         bounds: < "full" || "partition" > || [ < lower bound >, < upper bound > ]
      }
   }
}
```

The `$densify` stage takes a document with these fields:

## Behavior and Restrictions

.. _densify-field-restrictions:

### ``field`` Restrictions

For documents that contain the specified `field`,
`$densify` errors if:

- Any document in the collection has a ``field`` value  of type date and
  the `unit` field is not specified.

- Any document in the collection has a ``field`` value  of type numeric
  and the `unit` field is specified.

- The ``field`` name begins with ``$``. You must rename the field if
  you want to densify it. To rename fields, use `$project`.

- .. versionadded:: 8.1

     ``field`` shares its prefix with any field in the
     ``partitionByFields`` array. For example, the following combinations
     of ``field`` and ``partitionByFields`` result in an error:

     .. include:: /includes/densify-validation-examples.rst

.. _partition-by-fields-restrictions:

### ``partitionByFields`` Restrictions

`$densify` errors if any field name in the
`partitionByFields` array:

- Evaluates to a non-string value.
- Begins with ``$``.

.. _bounds-behavior:

### ``range.bounds`` Behavior

If `range.bounds` is an array:

- The lower bound indicates the start value for the added
  documents, irrespective of documents already in the collection.

- The lower bound is inclusive.

- The upper bound is exclusive.

- `$densify` does not filter out documents with
  `field` values outside of the specified
  bounds.

> **Note:** 

   Starting in MongoDB 8.0, `$densify` treats bounds with an equal
   lower and upper bound as an empty set and does not generate a document
   with the bound as the field value.

   In prior versions, `$densify` treats bounds with an equal lower
   and upper bound as a closed interval and generates a document with the
   bound value as a field value if the collection does not already contain
   a document with the bound value.

   For example, a `range.bounds` of ``[10, 10]`` generates an extra document
   with field value ``10`` in versions prior to 8.0, but does not generate such a
   document in 8.0 and later.

.. _densify-document-limit:

### Document Generation Limit

`$densify` returns an error if it generates more documents
than the limit set by the ``internalQueryMaxAllowedDensifyDocs``
parameter. By default, this limit is 500,000 documents.

To allow more generated documents, increase the value of the
``internalQueryMaxAllowedDensifyDocs`` parameter.

### Order of Output

`$densify` does not guarantee sort order of the documents
it outputs.

To guarantee sort order, use `$sort` on the field you want
to sort by.

## Examples

.. tabs-drivers::
   
   .. tab::
      :tabid: shell

      .. _densify-examples-time-series:

      Densify Time Series Data

      Create a ``weather`` collection that contains temperature readings over
      four hour intervals.

      .. code-block:: javascript

         db.weather.insertMany( [
            {
               "metadata": { "sensorId": 5578, "type": "temperature" },
               "timestamp": ISODate("2021-05-18T00:00:00.000Z"),
               "temp": 12
            },
            {
               "metadata": { "sensorId": 5578, "type": "temperature" },
               "timestamp": ISODate("2021-05-18T04:00:00.000Z"),
               "temp": 11
            },
            {
               "metadata": { "sensorId": 5578, "type": "temperature" },
               "timestamp": ISODate("2021-05-18T08:00:00.000Z"),
               "temp": 11
            },
            {
               "metadata": { "sensorId": 5578, "type": "temperature" },
               "timestamp": ISODate("2021-05-18T12:00:00.000Z"),
               "temp": 12
            }
         ] )

      This example uses the `$densify` stage to fill in the gaps
      between the four-hour intervals to achieve hourly granularity for the
      data points:

      .. code-block:: javascript

         db.weather.aggregate( [
            {
              $densify: {
                  field: "timestamp",
                  range: {
                    step: 1,
                    unit: "hour",
                    bounds:[ ISODate("2021-05-18T00:00:00.000Z"), ISODate("2021-05-18T08:00:00.000Z") ]
                  }
              }
            }
         ] )

      In the example:

      - The `$densify` stage fills in the gaps of time in between the
        recorded temperatures.

        - ``field: "timestamp"`` densifies the ``timestamp`` field.

      - ``range:``

        - ``step: 1`` increments the ``timestamp`` field by 1 unit.

        - ``unit: hour`` densifies the ``timestamp`` field by the hour.

        - ``bounds: [ ISODate("2021-05-18T00:00:00.000Z"), ISODate("2021-05-18T08:00:00.000Z") ]``
          sets the range of time that is densified.

      In the following output, the `$densify` stage fills in the gaps of time
      between the hours of ``00:00:00`` and ``08:00:00``.

      .. code-block:: javascript
         :emphasize-lines: 8-10, 17-19
         :copyable: false

         [
          {
            _id: ObjectId("618c207c63056cfad0ca4309"),
            metadata: { sensorId: 5578, type: 'temperature' },
            timestamp: ISODate("2021-05-18T00:00:00.000Z"),
            temp: 12
          },
          { timestamp: ISODate("2021-05-18T01:00:00.000Z") },
          { timestamp: ISODate("2021-05-18T02:00:00.000Z") },
          { timestamp: ISODate("2021-05-18T03:00:00.000Z") },
          {
            _id: ObjectId("618c207c63056cfad0ca430a"),
            metadata: { sensorId: 5578, type: 'temperature' },
            timestamp: ISODate("2021-05-18T04:00:00.000Z"),
            temp: 11
          },
          { timestamp: ISODate("2021-05-18T05:00:00.000Z") },
          { timestamp: ISODate("2021-05-18T06:00:00.000Z") },
          { timestamp: ISODate("2021-05-18T07:00:00.000Z") },
          {
            _id: ObjectId("618c207c63056cfad0ca430b"),
            metadata: { sensorId: 5578, type: 'temperature' },
            timestamp: ISODate("2021-05-18T08:00:00.000Z"),
            temp: 11
          }
          {
            _id: ObjectId("618c207c63056cfad0ca430c"),
            metadata: { sensorId: 5578, type: 'temperature' },
            timestamp: ISODate("2021-05-18T12:00:00.000Z"),
            temp: 12
          }
         ]

      .. _densify-examples-partitions:

      Densification with Partitions

      Create a ``coffee`` collection that contains data for two
      varieties of coffee beans:

      .. code-block:: javascript

         db.coffee.insertMany( [
           {
              "altitude": 600,
              "variety": "Arabica Typica",
              "score": 68.3
           },
           {
              "altitude": 750,
              "variety": "Arabica Typica",
              "score": 69.5
           },
           {
              "altitude": 950,
              "variety": "Arabica Typica",
              "score": 70.5
           },
           {
              "altitude": 1250,
              "variety": "Gesha",
              "score": 88.15
           },
           {
              "altitude": 1700,
              "variety": "Gesha",
              "score": 95.5,
              "price": 1029
           }
          ] )

      Densify the Full Range of Values

      This example uses `$densify` to densify the
      ``altitude`` field for each coffee ``variety``:

      .. code-block:: javascript
         :emphasize-lines: 7

         db.coffee.aggregate( [
           {
              $densify: {
                field: "altitude",
                partitionByFields: [ "variety" ],
                range: {
                    bounds: "full",
                    step: 200
                }
              }
          }
         ] )

      The example aggregation:

      - Partitions the documents by ``variety`` to create one grouping for
        ``Arabica Typica`` and one for ``Gesha`` coffee.

      - Specifies a ``full`` range, meaning that the data is densified
        across the full range of existing documents *for each partition*.

      - Specifies a ``step`` of ``200``, meaning new documents are created
        at ``altitude`` intervals of ``200``.

      The aggregation outputs the following documents:

      .. code-block:: javascript
         :emphasize-lines: 14,21-24,31-32,40-43
         :copyable: false

         [
          {
            _id: ObjectId("618c031814fbe03334480475"),
            altitude: 600,
            variety: 'Arabica Typica',
            score: 68.3
          },
          {
            _id: ObjectId("618c031814fbe03334480476"),
            altitude: 750,
            variety: 'Arabica Typica',
            score: 69.5
          },
          { variety: 'Arabica Typica', altitude: 800 },
          {
            _id: ObjectId("618c031814fbe03334480477"),
            altitude: 950,
            variety: 'Arabica Typica',
            score: 70.5
          },
          { variety: 'Gesha', altitude: 600 },
          { variety: 'Gesha', altitude: 800 },
          { variety: 'Gesha', altitude: 1000 },
          { variety: 'Gesha', altitude: 1200 },
          {
            _id: ObjectId("618c031814fbe03334480478"),
            altitude: 1250,
            variety: 'Gesha',
            score: 88.15
          },
          { variety: 'Gesha', altitude: 1400 },
          { variety: 'Gesha', altitude: 1600 },
          {
            _id: ObjectId("618c031814fbe03334480479"),
            altitude: 1700,
            variety: 'Gesha',
            score: 95.5,
            price: 1029
          },
          { variety: 'Arabica Typica', altitude: 1000 },
          { variety: 'Arabica Typica', altitude: 1200 },
          { variety: 'Arabica Typica', altitude: 1400 },
          { variety: 'Arabica Typica', altitude: 1600 }
         ]

      This image visualizes the documents created with `$densify`:

      .. figure:: /images/densification-full-range.png
         :alt: State of the coffee collection after full-range densifiction
         :figwidth: 700px

      .. include:: /includes/fact-densify-image-explanation.rst

      Densify Values within Each Partition

      This example uses `$densify` to only densify gaps in the
      ``altitude`` field within each ``variety``:

      .. code-block:: javascript
         :emphasize-lines: 7

         db.coffee.aggregate( [
          {
              $densify: {
                field: "altitude",
                partitionByFields: [ "variety" ],
                range: {
                    bounds: "partition",
                    step: 200
                }
              }
          }
         ] )

      The example aggregation:

      - Partitions the documents by ``variety`` to create one grouping for
        ``Arabica Typica`` and one for ``Gesha`` coffee.

      - Specifies a ``partition`` range, meaning that the data is densified
        within each partition.

        - For the ``Arabica Typica`` partition, the range is ``600``-``950``.

        - For the ``Gesha`` partition, the range is ``1250``-``1700``.

      - Specifies a ``step`` of ``200``, meaning new documents are created
        at ``altitude`` intervals of ``200``.

      The aggregation outputs the following documents:

      .. code-block:: javascript
         :emphasize-lines: 14,27-28
         :copyable: false

         [
          {
            _id: ObjectId("618c031814fbe03334480475"),
            altitude: 600,
            variety: 'Arabica Typica',
            score: 68.3
          },
          {
            _id: ObjectId("618c031814fbe03334480476"),
            altitude: 750,
            variety: 'Arabica Typica',
            score: 69.5
          },
          { variety: 'Arabica Typica', altitude: 800 },
          {
            _id: ObjectId("618c031814fbe03334480477"),
            altitude: 950,
            variety: 'Arabica Typica',
            score: 70.5
          },
          {
            _id: ObjectId("618c031814fbe03334480478"),
            altitude: 1250,
            variety: 'Gesha',
            score: 88.15
          },
          { variety: 'Gesha', altitude: 1450 },
          { variety: 'Gesha', altitude: 1650 },
          {
            _id: ObjectId("618c031814fbe03334480479"),
            altitude: 1700,
            variety: 'Gesha',
            score: 95.5,
            price: 1029
          }
         ]

      This image visualizes the documents created with `$densify`:

      .. figure:: /images/densification-by-partition.png
         :alt: State of the coffee collection after partition range densification
         :figwidth: 700px

      .. include:: /includes/fact-densify-image-explanation.rst

   .. tab::
      :tabid: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/sample-data-weather-intro.rst

      The following ``Weather`` and ``Point`` classes model the documents in
      the ``sample_weatherdata.data`` collection:

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Densify.snippet.weather-class.cs
         :language: csharp

      .. sharedinclude:: dbx/csharp/aggregation/rst-files/method-intro.rst

         .. replacement:: stage-name

            ``$densify`` 
        
         .. replacement:: method-name-and-link 

            `Densify() <{+csharp-api-docs+}/MongoDB.Driver/MongoDB.Driver.PipelineStageDefinitionBuilder.Densify.html>`__

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            filters to documents at coordinates ``[-47.9, 47.6]``, and then adds
            a document at every 15-minute interval between the two source
            documents. The code partitions the documents by the values of
            their ``Position.Coordinates`` field.

         .. replacement:: more-method-description

      .. literalinclude:: /code-examples/tested/csharp/driver/Aggregation/Builders/Densify.snippet.densify.cs
         :language: csharp
         :copyable: true
         :category: usage example

      The previous aggregation stage generates the following highlighted documents in the
      collection:

      .. code-block:: none
         :emphasize-lines: 2-4
         :copyable: false

         { _id: ObjectId("..."), position: { type: "Point", coordinates: [-47.9, 47.6] }, ts: 1984-03-05T13:00:00Z, ... }
         { position: { coordinates: [-47.9, 47.6] }, ts: 1984-03-05T13:15:00Z }
         { position: { coordinates: [-47.9, 47.6] }, ts: 1984-03-05T13:30:00Z }
         { position: { coordinates: [-47.9, 47.6] }, ts: 1984-03-05T13:45:00Z }
         { _id: ObjectId("..."), position: { type: "Point", coordinates: [-47.9, 47.6] }, ts: 1984-03-05T14:00:00Z, ... }

   .. tab::
      :tabid: nodejs

      .. include:: /includes/driver-examples/node/aggregation/sample-weather.rst

      The ``sample_weatherdata.data`` collection contains the following documents,
      which contain measurements for the same ``position`` field, one hour apart:

      .. code-block:: none
         :copyable: false

         {_id: new ObjectId(...), ts: 1984-03-05T13:00:00.000Z, position: {type: 'Point', coordinates: [-47.9, 47.6]}, ... },
         {_id: new ObjectId(...), ts: 1984-03-05T14:00:00.000Z, position: {type: 'Point', coordinates: [-47.9, 47.6]}, ... }

      .. include:: /includes/driver-examples/node/aggregation/stage-intro.rst

         .. replacement:: stage-name

            ``$densify``

         .. replacement:: stage-specific-info

         .. replacement:: method-description

            adds a document at every 15-minute interval between the previous two
            documents. The code then groups these documents by the values of
            their ``position.coordinates`` field
      
         .. replacement:: more-method-description

      .. literalinclude:: /includes/driver-examples/node/aggregation/examples.js
         :start-after: //start densify
         :end-before: //end densify
         :language: javascript
         :dedent: 2
    
      The previous aggregation stage generates the following highlighted
      documents in the collection:

      .. code-block:: none
         :emphasize-lines: 2-4
         :copyable: false

         { _id: new ObjectId(...), ts: 1984-03-05T13:00:00.000Z, position: {type: 'Point', coordinates: [-47.9, 47.6]}, ... },
         { position: { coordinates: [-47.9, 47.6] }, ts: 1984-03-05T13:15:00.000Z },
         { position: { coordinates: [-47.9, 47.6] }, ts: 1984-03-05T13:30:00.000Z },
         { position: { coordinates: [-47.9, 47.6] }, ts: 1984-03-05T13:45:00.000Z },
         { _id: new ObjectId(...), ts: 1984-03-05T14:00:00.000Z, position: {type: 'Point', coordinates: [-47.9, 47.6]}, ... }
