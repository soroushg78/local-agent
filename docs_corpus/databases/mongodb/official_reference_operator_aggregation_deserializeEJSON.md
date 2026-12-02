=======================================

# $deserializeEJSON (expression operator)

  :description: Converts Extended JSON to native BSON values, preserving original data types after parsing JSON strings. Parse entire documents or specific document fields. 

## Definition

.. expression:: $deserializeEJSON

   .. versionadded:: 8.3

   Converts Extended JSON (EJSON) format to native BSON values. You can
   use this expression to transform EJSON type wrappers into their
   corresponding BSON types after you parse a JSON string with
   `$convert`. 

## Syntax

```javascript
{
   $deserializeEJSON: {
      input: <expression>,
      onError: <expression>
   }
}
```

``$deserializeEJSON`` takes a document with the following fields:

## Behavior

### Type Wrapper Parsing

``$deserializeEJSON`` converts Extended JSON type wrappers to their
corresponding BSON types:

### Null and Missing Values

If the ``input`` value is null or missing, ``$deserializeEJSON``
returns null.

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Deserialize Extended JSON Document

The following example deserializes an Extended JSON document back to native
BSON types:

```javascript
.. input::
   :language: javascript

   db.movies.aggregate([
     {
       $match: { title: "Inception" }
     },
     {
       $project: {
         original: "$$ROOT",
         serialized: { $serializeEJSON: { input: "$$ROOT" } }
       }
     },
     {
       $project: {
         title: "$original.title",
         deserialized: { $deserializeEJSON: { input: "$serialized" } }
       }
     }
   ])

.. output::
   :language: javascript

   {
     _id: ObjectId("573a1398f29313caabcea974"),
     title: "Inception",
     deserialized: {
       _id: ObjectId("573a1398f29313caabcea974"),
       title: "Inception",
       year: 2010,
       runtime: 148,
       released: ISODate("2010-07-16T00:00:00.000Z"),
       cast: [
         "Leonardo DiCaprio",
         "Joseph Gordon-Levitt",
         "Ellen Page",
         "Tom Hardy"
       ],
       genres: [ "Action", "Sci-Fi", "Thriller" ],
       directors: [ "Christopher Nolan" ]
     }
   }
```

### Parse JSON String and Deserialize

The following example combines `$convert` with
``$deserializeEJSON`` to parse a JSON string and convert EJSON type
wrappers to BSON:

```javascript
.. input::
   :language: javascript

   db.aggregate([
     {
       $documents: [
         {
           jsonData: '{"_id":{"$oid":"507f1f77bcf86cd799439011"},' +
             '"title":"The Matrix",' +
             '"year":{"$numberInt":"1999"},' +
             '"rating":{"$numberDouble":"8.7"}}'
         }
       ]
     },
     {
       $project: {
         parsed: { 
           $convert: { 
             input: "$jsonData", 
             to: "object" 
           }
         }
       }
     },
     {
       $project: {
         movie: { $deserializeEJSON: { input: "$parsed" } }
       }
     }
   ])

.. output::
   :language: javascript

   {
     _id: ObjectId("..."),
     movie: {
       _id: ObjectId("507f1f77bcf86cd799439011"),
       title: "The Matrix",
       year: 1999,
       rating: 8.7
     }
   }
```

### Deserialize Specific Fields

You can deserialize specific fields containing EJSON type wrappers:

```javascript
.. input::
   :language: javascript

   db.movies.aggregate([
     {
       $match: { title: "Inception" }
     },
     {
       $project: {
         title: 1,
         serializedMetadata: {
           $serializeEJSON: {
             input: {
               releaseDate: "$released",
               runtime: "$runtime",
               rating: "$imdb.rating"
             }
           }
         }
       }
     },
     {
       $project: {
         title: 1,
         metadata: { $deserializeEJSON: { input: "$serializedMetadata" } }
       }
     }
   ])

.. output::
   :language: javascript

   {
     _id: ObjectId("573a1398f29313caabcea974"),
     title: "Inception",
     metadata: {
       releaseDate: ISODate("2010-07-16T00:00:00.000Z"),
       runtime: 148,
       rating: 8.8
     }
   }
```

### Use onError for Error Handling

The following example uses ``onError`` to provide a fallback value if
deserialization fails:

```javascript
db.data.aggregate([
  {
    $project: {
      result: { 
        $deserializeEJSON: { 
          input: "$ejsonField",
          onError: { error: "Invalid EJSON format" }
        }
      }
    }
  }
])
```

## Learn More

- `$serializeEJSON`
- `$convert`
- `$toString`
- The MongoDB Shell provides built-in methods to help work with
  Extended JSON. To learn more, see `mongosh-ejson`.
