.. _data-modeling-best-practices:

# Best Practices for Data Modeling in MongoDB

MongoDB's flexible data model allows you to strategically balance performance 
and adaptability while ensuring data consistency and integrity. In addition to 
the general guidance on :ref:`planning your schema 
<data-modeling-schema-design>`, consider the following best practices to 
optimize your data model and determine which :ref:`schema design pattern 
<schema-design-patterns>` may be best suited for your application use case.

## Plan Your Schema Early and Iterate

Plan and design your schema early in the development process.
This helps prevent performance issues as your application grows.

MongoDB's flexible schema lets you evolve your data model iteratively.
You can add new fields and new content types without rewriting existing
documents or migrating data. Depending on your application, you may want
to establish a simple schema to cover basic functionality before optimizing.

.. _data-modeling-schema-iteration-example:

### Modify Your Data Model

Consider the following example: 

You're tasked with building the backend of an online user learning platform 
that stores information on courses and their lessons. Initially, the 
platform only needs to store the following basic information for each course:

- Course title
- Instructor
- Description 
- Lessons, embedded as an array of sub-documents inside each course document. 
  At this time, each lesson sub-document only contains a title, description, and 
  presentation slides.

As the platform evolves, each course needs additional learning and testing
formats, such as videos, quizzes, assignments, and external resource links. 
Embedding all of this new data in each course document would make the data 
model too complex. 

Instead, consider creating a separate ``lessons`` collection. This way, you can 
link the ``course`` and ``lessons`` collections by using :ref:`reference 
<data-modeling-referencing>` IDs. By using references, each lesson can include 
different content types and be more flexible for future format changes.

.. _data-modeling-decisions:
.. _embedded-vs-linked-data:
.. _embedding-vs-references:

## Link Related Data

When you design your data model in MongoDB, consider the structure of
your documents and the ways your application uses data from related
entities.

To link related data, you can either:

- Embed related data within a single document.

- Reference related data stored in a separate collection.

For examples of when to use embedding or referencing, refer to the following 
table: 

To learn more about use cases, performance considerations, and benefits for each 
data-linking method, see: 

- `data-modeling-embedding`
- `data-modeling-referencing`

## Duplicate Data

When you embed related data in a single document, you may duplicate data
between two collections. Duplicating data lets your application query
related information about multiple entities in a single query while
logically separating entities in your model.

Before you duplicate data, consider the following factors:

- The performance benefit for reads when data is duplicated. Duplicating
  data can remove the need to perform joins across multiple collections,
  which can improve application performance.

- How often the duplicated data needs to be updated. The extra logic needed to 
  handle infrequent updates is less costly than performing joins (lookups) on 
  read operations. However, frequently updating duplicate data can cause heavy 
  workloads and performance issues. 

The following table lists the different types of duplicate data that might exist 
in your schema: 

If you don't need to update the duplicated data often, minimal
additional work would be required to keep the two collections consistent.
However, if the duplicated data is updated often, using a :ref:`reference
<data-modeling-referencing>` to link related data may be a better approach.

For examples on how duplicating related data can help optimize your data model, 
see `data-modeling-duplicate-data`.

### Enforce Data Consistency

If you duplicate data in your schema, you need to decide how to keep your 
data consistent across multiple collections. For example, an e-commerce 
platform likely requires continuously up-to-date data to provide the real-time 
status of its product stock. On the other hand, applications that handle data 
for longer-term strategic decisions, such as social media analytics, can 
tolerate reading slightly stale data.

You can enforce data consistency in your application with any of the following
methods:

- `Embedding related data`
- `Transactions`
- `Atlas Database Triggers`

To learn more about each data consistency enforcement method, their use cases, 
and their performance tradeoffs, see `data-modeling-data-consistency`.

## Enforce Schema with Validation Rules

Your schema validation needs depend on how your application organizes
data. Schema validation is most useful for an established application
with a defined data structure.

> **Note:** 

   Schema validation rules are also flexible, so they don't need to cover every 
   field in a document, unless your application requires that they do.

You can use schema validation in the following scenarios:

- For an ``events`` collection, ensure that the ``start_date`` field
  stores only a date, not a string. Consistent types prevent unexpected
  values in connecting applications.

- For a ``store`` collection, ensure that the ``accepted_credit_cards``
  field contains only accepted card types, such as
  ``["Visa", "MasterCard", "American Express"]``. This rule prevents
  users from entering unsupported values.

- For a ``students`` collection, ensure that the ``gpa`` field is
  always a positive floating-point number. This rule prevents data
  entry errors.

To learn more, see `schema-validation-overview`.

.. _data-model-indexes:

## Index Commonly Queried Fields

When designing your data model, think about how you access and store your data. 
If you frequently query, filter, sort, or join specific fields, consider 
creating `indexes` on those fields. With indexes, MongoDB can:

- Return query results faster
- Sort results more efficiently 
- Optimize ``$lookup`` and ``$group`` operations 
- Reduce CPU and I/O usage

As your application grows, :ref:`monitor your deployment's index use 
<indexes-measuring-use>` to ensure that your indexes still support relevant 
queries.

When you create indexes, consider the following index behaviors: 

- Each index requires at least 8 kB of data space.

- Adding an index has some negative performance impact for write
  operations. For collections with high write-to-read ratio, indexes
  are expensive since each insert must also update any indexes.

- Collections with high read-to-write ratio often benefit from
  additional indexes. Indexes do not affect un-indexed read operations.

- When active, each index consumes disk space and memory. This usage
  can be significant and should be tracked for capacity planning,
  especially for concerns over working set size.

For more information on indexes, see `indexing-strategies`.

## Additional Considerations

When developing a data model, analyze all of your application's 
`read and write operations` in conjunction with the following 
considerations.

### Atomicity

In MongoDB, a write operation is :term:`atomic <atomic operation>` on the level 
of a single document. This means that even if an update operation affects several 
sub-documents, either all of those sub-documents are updated, or the operation 
fails entirely and no updates occur.

A denormalized data model that uses embedded documents and arrays combines all 
related data in a single document instead of normalizing across multiple 
documents and collections. This data model allows atomic operations, in contrast
to a normalized model where operations affect multiple documents and 
collections. For an example data model that provides atomic updates for a single 
document, see `data-modeling-atomic-operation`.

For data models that store references between related pieces of data, the 
application must issue separate read and write operations to retrieve and modify 
these related pieces of data.

### Data Lifecycle Management

Data lifecycle management refers to the process of managing data 
from creation and storage to archiving and deletion. To ensure schema 
cost-efficiency, performance, and security, consider data life cycle management 
when making data modeling decisions.

If your application requires some data to persist in the database for a limited 
period of time, consider using the :ref:`Time to Live or TTL feature 
<ttl-collections>`. For example, TTL collections could be useful for managing 
user login sessions on a web application, where sessions are set to 
automatically expire after 30 minutes of inactivity. This means that MongoDB 
automatically deletes the session documents after the specified time period.

Additionally, if your application only uses recently inserted
documents, consider `manual-capped-collection`. Capped collections
provide *first-in-first-out* (FIFO) management of inserted documents
and efficiently support operations that insert and read documents based
on insertion order.

### Hardware Constraints

When you design your schema, consider your deployment's hardware,
especially the amount of available RAM. Larger documents use more RAM,
which may cause your application to read from disk and degrade
performance. When possible, design your schema so only relevant fields
are returned by queries, ensuring that your application's
:term:`working set` does not grow unnecessarily large.

.. _faq-small-documents:

### Small Documents

Each MongoDB document contains a certain amount of overhead. This
overhead is normally insignificant but becomes significant if all
documents are just a few bytes, as might be the case if the documents
in your collection only have one or two fields.

Consider the following suggestions and strategies for optimizing
storage utilization for these collections:

- Use the ``_id`` field explicitly.

  MongoDB clients automatically add an ``_id`` field to each document
  and generate a unique 12-byte :term:`ObjectId` for the ``_id``
  field. Furthermore, MongoDB always indexes the ``_id`` field. For
  smaller documents, this may use a significant amount of
  space.

  To optimize storage use, you can explicitly specify a value for the ``_id`` 
  field when inserting documents into the collection. This allows 
  applications to store a value in the ``_id`` field that would have occupied 
  space in another portion of the document. This value must be unique, as the
  ``_id`` field uniquely identifies documents in a collection.

- Use shorter field names.

  .. note::

     While shortening field names can reduce BSON size in MongoDB, it's often 
     more effective to modify the overall document model to reduce BSON size. 
     Shortening field names might reduce expressiveness, and does not affect the 
     size of indexes, as indexes have a predefined structure that does not 
     incorporate field names.

  MongoDB stores all field names in every document. For most
  documents, this represents a small fraction of the space used by a
  document; however, for small documents the field names may represent
  a proportionally large amount of space. Consider a collection of
  small documents that resemble the following:

  .. code-block:: javascript

     { last_name : "Smith", best_score: 3.9 }

  If you shorten the field named ``last_name`` to ``lname`` and the
  field named ``best_score`` to ``score``, as follows, you could save 9
  bytes per document.

  .. code-block:: javascript

     { lname : "Smith", score : 3.9 }

- Embed documents.

  In some cases you may want to embed documents in other documents and
  save on the per-document overhead. See
  `faq-developers-embed-documents`.

## Learn More

To learn more about how to structure your documents and define 
your schema, see MongoDB University's `Data Modeling
<https://learn.mongodb.com/learning-paths/data-modeling-for-mongodb>`__ course.

.. toctree::
   :titlesonly: 
   :hidden: 

   Embedded Data </data-modeling/embedding>
   Reference Data </data-modeling/referencing>
   Duplicate Data </data-modeling/handle-duplicate-data>
   Data Consistency </data-modeling/data-consistency>
   Schema Validation </core/schema-validation>
