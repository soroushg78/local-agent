.. _split-chunks-sharded-cluster:

# Split Chunks in a Sharded Cluster

MongoDB automatically splits :term:`chunks <chunk>` to ensure a
fair distribution of data across the cluster and the
`AutoMerger` automatically merges
adjacent chunks residing on the same shard.

To split chunks manually, use the `split` command with either
fields ``middle`` or ``find``. `~bin.mongosh` provides the
helper methods `sh.splitFind()` and `sh.splitAt()`.

`~sh.splitFind()` splits the chunk that contains the *first*
document returned that matches this query into two equally sized chunks.
You must specify the full namespace (i.e. "``<database>.<collection>``")
of the sharded collection to `~sh.splitFind()`. The query in
`~sh.splitFind()` does not need to use the shard key, though it
nearly always makes sense to do so.

.. example::

   The following command splits the chunk that contains the value of
   ``63109`` for the ``zipcode`` field in the ``people`` collection of
   the ``records`` database:

   .. code-block:: javascript

      sh.splitFind( "records.people", { "zipcode": "63109" } )

Use `~sh.splitAt()` to split a chunk in two, using the queried
document as the lower bound in the new chunk:

.. example::

   The following command splits the chunk that contains the value of
   ``63109`` for the ``zipcode`` field in the ``people`` collection of
   the ``records`` database.

   .. code-block:: javascript

      sh.splitAt( "records.people", { "zipcode": "63109" } )

> **Note:** 

   `~sh.splitAt()` does not necessarily split the chunk
   into two equally sized chunks. The split occurs at the location of
   the document matching the query, regardless of where that document is
   in the chunk.

.. seealso::

   `initial-chunks-empty-collection`
