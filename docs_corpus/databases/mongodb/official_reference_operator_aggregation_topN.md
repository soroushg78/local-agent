.. _topN_accumulator_operator:

# $topN (accumulator operator)

## Definition

.. group:: $topN

Returns an aggregation of the top ``n`` elements within a group,
according to the specified sort order. If the group contains
fewer than ``n`` elements, ``$topN`` returns all elements in the
group.

> **Note:** Other Uses of ``$topN``

   This page describes ``$topN`` when used as an **accumulator**.
   Accumulators return an aggregated value across a group of input
   documents.

   You can also use ``$topN`` in these other contexts:

   - :window:`$topN (window function) <$topN>`, which returns the
     top ``n`` elements from documents in a particular window
     according to the specified sort order.

   - `$topN (expression)`, which returns the
     top ``n`` elements from an array.

## Syntax

```javascript
{
   $topN:
      {
         n: <expression>,
         sortBy: { <field1>: <sort order>, <field2>: <sort order> ... },
         output: <expression>
      }
}
```

## Behavior

### Null and Missing Values

- ``$topN`` does not filter out null values.
- ``$topN`` converts missing values to null which are preserved in
  the output.

```javascript
db.aggregate( [
   {
      $documents: [
         { playerId: "PlayerA", gameId: "G1", score: 1 },
         { playerId: "PlayerB", gameId: "G1", score: 2 },
         { playerId: "PlayerC", gameId: "G1", score: 3 },
         { playerId: "PlayerD", gameId: "G1"},
         { playerId: "PlayerE", gameId: "G1", score: null }
      ]
   },
   {
      $group:
      {
         _id: "$gameId",
         playerId:
            {
               $topN:
                  {
                     output: [ "$playerId", "$score" ],
                     sortBy: { "score": 1 },
                     n: 3
                  }
            }
      }
   }
] )
```

In this example:

- `$documents` creates the literal documents that contain
  player scores.
- `$group` groups the documents by ``gameId``. This
  example has only one ``gameId``, ``G1``.
- ``PlayerD`` has a missing score and ``PlayerE`` has a
  null ``score``. These values are both considered as null.
- The ``playerId`` and ``score`` fields are specified as
  ``output : ["$playerId"," $score"]`` and returned as array values.
- Because of the ``sortBy: { "score" : 1 }``, the null values are
  sorted to the front of the returned ``playerId`` array.

```javascript
[
   {
      _id: 'G1',
      playerId: [ [ 'PlayerD', null ], [ 'PlayerE', null ], [ 'PlayerA', 1 ] ]
   }
]
```

### BSON Data Type Sort Ordering

When sorting different types, the order of :ref:`BSON data types
<bson_sort_order>` is used to determine ordering. As an example,
consider a collection whose values consist of strings and numbers.

- In an ascending sort, string values are sorted after numeric values.
- In a descending sort, string values are sorted before numeric values.

```javascript
db.aggregate( [
   {
      $documents: [
         { playerId: "PlayerA", gameId: "G1", score: 1 },
         { playerId: "PlayerB", gameId: "G1", score: "2" },
         { playerId: "PlayerC", gameId: "G1", score: "" }
      ]
   },
   {
      $group:
         {
            _id: "$gameId",
            playerId: {
               $topN:
               {
                  output: ["$playerId","$score"],
                  sortBy: {"score": -1},
                  n: 3
               }
            }
         }
   }
] )
```

In this example:

- ``PlayerA`` has an integer score.
- ``PlayerB`` has a string ``"2"`` score.
- ``PlayerC`` has an empty string score.

Because the sort is in descending ``{ "score" : -1 }``, the string
literal values are sorted before ``PlayerA``'s numeric score:

```javascript
[
   {
      _id: "G1",
      playerId: [ [ "PlayerB", "2" ], [ "PlayerC", "" ], [ "PlayerA", 1 ] ]
   }
]
```

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

### Find the Three Highest-Rated Movies in a Single Genre

You can use the ``$topN`` accumulator to find the three
highest-rated movies in the ``Short`` genre.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/topN/find-top-three-shorts.js
   :language: javascript
   :category: syntax example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/topN/find-top-three-shorts-output.sh
   :visible: false
   :language: javascript
```

The example pipeline:

- Uses `$match` to restrict the input to ``Short`` movies
  that include an ``imdb.rating`` value.
- Uses `$group` to place the matched movies into a single
  ``Short`` group.
- Uses ``sortBy: { "imdb.rating": -1, title: 1 }`` to rank movies
  by rating and use ``title`` as a tie-breaker.
- Specifies the fields returned by ``$topN`` with
  ``output: [ "$title", "$imdb.rating" ]``.
- Uses ``$topN`` to return the top three matching movies with
  ``n: 3``.

### Find the Highest-Rated Movies for Each Genre

You can use the ``$topN`` accumulator to find the highest-rated
movies for each genre.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/topN/find-top-per-genre.js
   :language: javascript
   :category: syntax example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/topN/find-top-per-genre-output.sh
   :visible: false
   :language: javascript
```

The example pipeline:

- Uses `$unwind` to expand each movie's ``genres`` array.
- Uses `$match` to keep only documents that include an
  ``imdb.rating`` value.
- Uses `$group` to group the results by genre.
- Specifies the fields returned by ``$topN`` with
  ``output: [ "$title", "$imdb.rating" ]``.
- Uses ``sortBy: { "imdb.rating": -1, title: 1 }`` to rank movies
  by rating and use ``title`` as a deterministic tie-breaker.
- Uses ``$topN`` to return the top three movies for each genre with
  ``n: 3``.
- Uses `$sort` and `$limit` to show the first
  five genres alphabetically.

.. _topN-dynamic-n:

### Set n Dynamically Based on the Group Key

You can assign the value of ``n`` dynamically. The following
example uses the `$cond` expression to return different
numbers of movies based on content rating.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/topN/compute-n-based-on-group-key.js
   :language: javascript
   :category: syntax example
   :emphasize-lines: 13

.. output:: /code-examples/tested/command-line/mongosh/aggregation/accumulators/topN/compute-n-based-on-group-key-output.sh
   :visible: false
   :language: javascript
```

The example pipeline:

- Uses `$match` to keep only movies with ``G``, ``PG``,
  ``PG-13``, or ``R`` content ratings that include an
  ``imdb.rating`` value.
- Uses `$group` to group the results by content rating
  with ``_id: { rated: "$rated" }``.
- Specifies the fields returned by ``$topN`` with
  ``output: { title: "$title", rating: "$imdb.rating" }``.
- If the content rating is ``PG`` then ``n`` is 3. Otherwise,
  ``n`` is 1.
- Uses ``sortBy: { "imdb.rating": -1 }`` to find the top ``n``
  movies based on IMDb score.
- Sorts the results by content rating in alphabetical order.

## Learn More

- `agg-pipeline-limits`
- `bson-types-comparison-order`
