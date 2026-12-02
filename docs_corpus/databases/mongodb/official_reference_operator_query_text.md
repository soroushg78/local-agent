================================

# $text (query predicate operator)

This page describes the ``$text`` operator for self-managed deployments.

## Definition

.. query:: $text

   ``$text`` performs a text query on fields indexed with a
   `text index`. 

## Compatibility

.. |operator-method| replace:: ``$text``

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

   
A ``$text`` expression has the following syntax:

```javascript
{
  $text: {
    $search: <string>,
    $language: <string>,
    $caseSensitive: <boolean>,
    $diacriticSensitive: <boolean>
  }
}
```

The ``$text`` operator accepts these fields:

.. |object-behavior| replace:: `text-query-operator-behavior`
.. |text-obj| replace:: text search

By default, ``$text`` does not sort results by score. See
`text-operator-text-score` for details on score sorting.

.. _text-query-operator-behavior:

## Behavior

### Restrictions

- A query can specify only one ``$text`` expression.

- ``$text`` cannot appear in `$nor` expressions.

- ``$text`` cannot appear in `$elemMatch` query or
  projection expressions.

- All `$or` clauses must be indexed to use ``$text``.

- .. include:: /includes/fact-hint-text-query-restriction.rst

- Queries with ``$text`` cannot use `$natural` sort.

  .. |operation| replace:: ``$text`` expression

- .. include:: /includes/fact-special-indexes-and-text.rst

- .. include:: /includes/extracts/views-unsupported-text-search.rst

- `Stable API` V1 does not support ``$text``
  for index creation.

If using the ``$text`` operator in aggregation, the following
restrictions also apply.

- The `$match` stage that includes a ``$text`` must be
  the **first** stage in the pipeline.

- A ``$text`` operator can only occur once in the stage.

- The ``$text`` operator expression cannot appear in
  `$or` or `$not` expressions.

- ``$text``, by default, does not return the matching documents in order
  of matching scores. To sort by descending score, use the
  `$meta` aggregation expression in the `$sort` stage.

.. |text-object| replace:: ``$text``
.. |meta-object| replace:: `$meta` projection operator
.. |sort-object| replace:: `~cursor.sort()` method

### ``$search`` Field

In the ``$search`` field, specify the words that MongoDB uses to
query the `text index`.

> **Note:** 

   The ``$search`` field differs from the MongoDB Atlas :atlas:`$search
   aggregation stage </reference/atlas-search/query-syntax/>`.
   The ``$search`` stage provides full-text search and is
   available only on MongoDB Atlas.

.. _text-operator-exact-string:

### Exact Strings

To match an exact multi-word string instead of individual terms,
enclose the string in escaped double quotes (``\"``): as in:

```javascript
"\"ssl certificate\""
```

If the ``$search`` string of a ``$text`` operation includes a multi-word string
and individual terms, ``$text`` only matches the documents that include the
multi-word string.

For example, this ``$search`` string returns documents with the
exact string ``"ssl certificate"``:

```javascript
"\"ssl certificate\" authority key"
```

.. _text-operator-term-negation:

### Negations

Prefix a word with a hyphen-minus (``-``) to negate it:

- Negated words exclude documents that contain the negated word
  from the result set.

- A string with only negated words matches no documents.

- Hyphenated words like ``pre-market`` are not negations.
  MongoDB treats the hyphen as a delimiter. To negate
  ``market``, use ``pre -market``.

MongoDB applies all negations to the operation with logical ``AND``.

### Match Operation

### Stop Words

MongoDB ignores language-specific stop words such as ``the`` and
``and`` in English.

.. _match-operation-stemmed-words:

### Stemmed Words

With case and diacritic insensitivity, ``$text`` matches the
complete *stemmed* word. If a document field contains
``blueberry``, a ``$search`` term of ``blue`` does not match.
However, ``blueberry`` or ``blueberries`` do match.

.. _case-sensitivity-and-stemming:

### Case Sensitivity and Stemmed Words

With case sensitivity enabled (``$caseSensitive: true``), if the suffix stem 
contains uppercase letters, ``$text`` matches the exact word.

.. _diacritic-sensitivity-and-stemming:

### Diacritic Sensitivity and Stemmed Words

With :ref:`diacritic sensitivity
<text-operator-diacritic-sensitivity>` enabled
(``$diacriticSensitive: true``), if the suffix stem contains
diacritic marks, ``$text`` matches the exact word.

.. _text-operator-case-sensitivity:

### Case Insensitivity

``$text`` defaults to the case insensitivity of the :ref:`text
<index-type-text>` index:

- The version 3 `text index` is
  case insensitive for Latin characters with or without diacritics
  and non-Latin alphabets like Cyrillic.

- Earlier versions are case insensitive for Latin characters
  without diacritics (``[A-z]``).

### Enabling Case Sensitivity

Specify ``$caseSensitive: true`` to enable case sensitivity when
the text index is case insensitive.

### Case Sensitivity Process

When ``$caseSensitive: true`` and the text index is case
insensitive, ``$text``:

- Queries the text index for case-insensitive and
  diacritic-insensitive matches.

- Filters results to return only documents matching the specified
  case.

When ``$caseSensitive: true`` and the suffix stem contains
uppercase letters, ``$text`` matches the exact word.

Enabling ``$caseSensitive: true`` may reduce performance.

.. _text-operator-diacritic-sensitivity:

### Diacritic Insensitivity

``$text`` defaults to the diacritic insensitivity of the
`text` index:

- Version 3 :ref:`text index
  <text-index-diacritic-insensitivity>` is diacritic insensitive.
  The index does not distinguish between characters with diacritic
  marks and their non-marked counterparts (``é``, ``ê``, ``e``).

- Earlier versions are diacritic sensitive.

### Enabling Diacritic Sensitivity

Specify ``$diacriticSensitive: true`` to enable diacritic
sensitivity with version 3 text indexes.

Earlier text index versions are always diacritic sensitive, so
``$diacriticSensitive`` has no effect.

### Diacritic Sensitivity Process

With version 3 text indexes and ``$diacriticSensitive: true``,
``$text``:

- Queries the diacritic-insensitive text index.

- Filters results to return only documents matching the diacritic
  marks in the specified terms.

Enabling ``$diacriticSensitive: true`` may reduce performance.

With earlier text index versions, ``$diacriticSensitive: true``
queries the already diacritic-sensitive text index.

When ``$diacriticSensitive: true`` and the suffix stem contains
diacritic marks, ``$text`` matches the exact word.

.. seealso::

   `match-operation-stemmed-words`

.. _text-operator-text-score:

### Text Score

The ``$text`` operator assigns a score to each result document. The
score represents the relevance of a document to a given query. The score
can be part of a |sort-object| specification as well as part of the
projection expression. The ``{ $meta: "textScore" }`` expression
provides information on the processing of the ``$text`` operation. See
|meta-object| for details on accessing the score for projection or sort.

### Memory Limits

.. versionchanged:: 8.3

Starting in MongoDB 8.3, the query engine limits the ``TextOr`` stage
memory usage to 100 megabytes. The ``TextOr`` stage processes
`$text` queries that read text score metadata. For example,
``TextOr`` processes queries that sort results by text score. If the
``TextOr`` stage exceeds this limit:

- If ``allowDiskUse`` is ``true``, the stage spills intermediate
  results to disk.
- If ``allowDiskUse`` is ``false``, the query fails with an
  exceeded memory limit error.

In earlier versions, the ``TextOr`` stage had no memory limit and
consumed RAM without restrictions, risking out-of-memory (OOM)
errors.

.. _text-query-examples:

## Examples

The examples on this page use data from the :ref:`sample_mflix dataset
<sample-mflix>`. For details on how to load this dataset into your self-managed
MongoDB deployment, see `Load the Sample Dataset`.
If you made any modifications to the sample databases, you may need to drop and
recreate the databases to run the examples on this page. 

The examples assume a `version 3 text`
index on the ``title`` and ``fullplot`` fields:

code-examples/tested/command-line/mongosh/operators/text/text-create-index.snippet.text-create-index.js
   :language: javascript
   :copyable: true
   :category: usage example

### Search for a Single Word

This example specifies ``baseball`` in the ``$search`` string. The
query returns documents containing the stemmed version of
``baseball`` in the indexed ``title`` or ``fullplot`` fields:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-single-word.snippet.text-search-single-word.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-single-word-output.sh
   :language: javascript
```

### Match Any Search Term

A space-delimited ``$search`` string performs a logical ``OR`` on
each term. MongoDB returns documents containing any of the terms.

This example specifies two space-delimited terms. The query returns
documents containing the stemmed versions of ``baseball`` **or**
``colorado`` in the indexed ``title`` or ``fullplot`` fields:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-multi-term.snippet.text-search-multi-term.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-multi-term-output.sh
   :language: javascript
```

### Search for an Exact String

Escape the quotes to match an exact multi-word string.

This example matches the exact phrase ``ken burns``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-exact-phrase.snippet.text-search-exact-phrase.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-exact-phrase-output.sh
   :language: javascript
```

This example performs a logical OR of two exact strings:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-exact-phrase-or.snippet.text-search-exact-phrase-or.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-exact-phrase-or-output.sh
   :language: javascript
```

### Exclude Documents That Contain a Term

Prefix a term with ``-`` to exclude documents containing that term.

This example matches documents containing ``baseball`` or
``colorado`` but not ``sport`` (stemmed versions):

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-negation.snippet.text-search-negation.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-negation-output.sh
   :language: javascript
```

.. _ex-text-search-score:

### Relevance Score Examples

.. _ex-return-text-search-score:

### Return the Relevance Score

This example queries for ``baseball`` and uses
`$meta` to append the relevance score to each
matching document. The returned document includes a ``score``
field with the relevance score:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-score.snippet.text-search-score.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-score-output.sh
   :language: javascript
```

.. _ex-sort-limit-two:

### Return Top 2 Matching Documents

Use `~cursor.limit()` with `~cursor.sort()` to
return the top matching documents.

This example queries for ``baseball`` **or** ``colorado``, sorts by
descending score, and limits results to the top two documents:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-top-two.snippet.text-search-top-two.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-top-two-output.sh
   :language: javascript
```

.. _text-operator-example-compound-sort:

### Combine $text with Other Query and Sort Operations

This example matches documents where ``runtime`` is greater
than ``1000`` and the indexed fields contain ``baseball`` or
``colorado``. It sorts by ascending ``year``, then descending
relevance score:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-sort-combined.snippet.text-search-sort-combined.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-sort-combined-output.sh
   :language: javascript
```

### Query a Different Language

The rest of the examples on this page use an ``articles`` collection with a
`version 3 text` index on ``subject``:

code-examples/tested/command-line/mongosh/operators/text/text-articles-create-index.snippet.text-articles-create-index.js
   :language: javascript
   :copyable: true
   :category: usage example

The collection contains the following documents:

code-examples/tested/command-line/mongosh/operators/text/text-articles-insert-data.snippet.text-articles-insert-data.js
   :language: javascript
   :copyable: true
   :category: usage example

Use ``$language`` to specify the language that determines stop
words, stemmer, and tokenizer rules for the ``$search`` string.

If you specify a ``default_language`` value of ``none``, the text index
parses through each word in the field, including stop words, and ignores
suffix stemming.

This example specifies ``es`` (Spanish) as the language:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-language.snippet.text-search-language.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-language-output.sh
   :language: javascript
```

You can also specify languages by name, such as ``spanish``. See
`text-search-languages` for supported languages.

.. _ex-sort-text-search-score:

### Sort by Relevance Score

### Case and Diacritic Insensitivity

``$text`` defaults to the case and diacritic insensitivity of the
text index. Version 3 text indexes are diacritic insensitive and
case insensitive for Latin characters with diacritics and non-Latin
alphabets like Cyrillic. See :ref:`text Index Case Insensitivity
<text-index-case-insensitivity>` and :ref:`text Index Diacritic
Insensitivity <text-index-diacritic-insensitivity>`.

This example performs a case and diacritic insensitive query.
Using version 3 text indexes, the query matches documents
containing the stemmed versions of the search terms:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-case-diacritic-insensitive.snippet.text-search-case-diacritic-insensitive.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-case-diacritic-insensitive-output.sh
   :language: javascript
```

Earlier text index versions would not match any documents.

.. _text-operator-case-sensitive-search:

### Case Sensitivity

Enable case sensitivity with ``$caseSensitive: true``. This may
reduce performance.

### Case-Sensitive Term Search

This example performs a case-sensitive query for ``Coffee``:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-case-sensitive-term.snippet.text-search-case-sensitive-term.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-case-sensitive-term-output.sh
   :language: javascript
```

### Case-Sensitive Exact String Search

This example performs a case-sensitive query for an exact
multi-word string:

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-case-sensitive-exact.snippet.text-search-case-sensitive-exact.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-case-sensitive-exact-output.sh
   :language: javascript
```

### Case-Sensitive Negated Term Search

You can use case sensitivity with negated terms (terms prefixed
with ``-``).

This example performs a case-sensitive query for documents
containing ``Coffee`` but not ``shop`` (stemmed versions):

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-case-sensitive-negated.snippet.text-search-case-sensitive-negated.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-case-sensitive-negated-output.sh
   :language: javascript
```

### Diacritic Sensitivity

Enable diacritic sensitivity with version 3 :ref:`text
<index-type-text>` indexes using ``$diacriticSensitive: true``.
This may reduce performance.

### Diacritic-Sensitive Term Search

This example performs a diacritic-sensitive query for ``CAFÉ``
(stemmed version):

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-diacritic-sensitive-term.snippet.text-search-diacritic-sensitive-term.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-diacritic-sensitive-term-output.sh
   :language: javascript
```

### Diacritic-Sensitive Negated Term Search

You can use diacritic sensitivity with negated terms (terms
prefixed with ``-``).

This example performs a diacritic-sensitive query for documents
containing ``leches`` but not ``cafés`` (stemmed versions):

```javascript
.. input:: /code-examples/tested/command-line/mongosh/operators/text/text-search-diacritic-sensitive-negated.snippet.text-search-diacritic-sensitive-negated.js
   :language: javascript
   :category: usage example

.. output:: /code-examples/tested/command-line/mongosh/operators/text/text-search-diacritic-sensitive-negated-output.sh
   :language: javascript
```

.. seealso::

   - `index-type-text`
   - `match-operation-stemmed-words`
   - `text-operator-exact-string`
   - `text-operator-term-negation`
   - `text-operator-case-sensitivity`
   - `case-sensitivity-and-stemming`
   - `text-operator-diacritic-sensitivity`
   - `diacritic-sensitivity-and-stemming`
   - `$meta`
   - `text-agg`
