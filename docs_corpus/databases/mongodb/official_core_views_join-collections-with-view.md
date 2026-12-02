.. _manual-views-lookup:

# Use a View to Join Two Collections

Use `$lookup` to create a view over two collections.
Applications can query the view without constructing or
maintaining complex pipelines.

## Example

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Create a Joined View

code-examples/tested/command-line/mongosh/aggregation/stages/lookup/create-view.snippet.create-view.js
   :language: javascript
   :copyable: true
   :category: usage example

In the example:

- The `$match` stage filters the ``movies`` collection to
  documents released in 2014 onward.
- The `$lookup` stage uses the ``_id`` field in the
  ``movies`` collection to join documents in the ``comments``
  collection that have a matching ``movie_id`` field.
- The matching documents are added as an array in the
  ``movieComments`` field.
- The `$project` stage selects a subset of the available
  fields, including ``numComments``, which is the count of comments
  for each movie.

### Query the View

Query the view for the five movies with the most comments:

code-examples/tested/command-line/mongosh/aggregation/stages/lookup/query-view.snippet.query-view.js
   :language: javascript
   :copyable: true
   :category: usage example

```javascript
[
  { _id: '<title>', totalComments: <num> },
  { _id: '<title>', totalComments: <num> },
  { _id: '<title>', totalComments: <num> },
  { _id: '<title>', totalComments: <num> },
  { _id: '<title>', totalComments: <num> }
]
```
