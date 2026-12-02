.. _sh-move-chunk:

# sh.moveChunk() (mongosh method)

## Definition

.. method:: sh.moveChunk(namespace, query, destination)

   Moves the :term:`chunk` that contains the document specified by the
   ``query`` to the ``destination`` shard. `sh.moveChunk()`
   provides a wrapper around the `moveChunk` database
   command.

   .. important:: In most circumstances, allow the :term:`balancer` to
      automatically migrate :term:`chunks <chunk>`, and avoid calling
      `sh.moveChunk()` directly.

   .. warning:: 
      
      This command cannot be used for hashed shard keys, as it 
      uses the ``find`` option from the `moveChunk` command. 
      To move a chunk with a :term:`hashed shard key`, use the 
      `moveChunk` command specifying the ``bounds`` field. 

   .. |dbcommand| replace:: `moveChunk` command
   .. include:: /includes/fact-mongosh-shell-method-alt.rst

   `sh.moveChunk()` takes the following arguments:
    
   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``namespace``
   
        - string
   
        - The :term:`namespace` of the sharded collection that contains the
          chunk to migrate.
          
          
   
      * - ``query``
   
        - document
   
        - An equality match on the shard key that selects the chunk to move.
          
          
   
      * - ``destination``
   
        - string
   
        - The ID of the recipient shard.

   .. include:: /includes/retrieve-shard-id-note.rst       
          
   By default, MongoDB cannot move a chunk if the number of documents
   in the chunk is greater than 2 times the result of dividing the
   configured `chunk size` by the average
   document size. The `moveChunk` command can specify the 
   `forceJumbo` option to allow for the manual 
   migration of chunks too large to move, with or without the 
   `jumbo` label. See `moveChunk` 
   command for details.

.. seealso::

   - `moveChunk`
   - `sh.splitAt()`
   - `sh.splitFind()`
   - `/sharding`, and :ref:`chunk migration
     <sharding-chunk-migration>`

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is not supported in M0 and {+flex-clusters+}.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Example

Given the ``people`` collection in the ``records`` database, the
following operation finds the chunk that contains the documents with the
``zipcode`` field set to ``53187`` and then moves that chunk to the
shard named ``shard0019``:

```javascript
sh.moveChunk("records.people", { zipcode: "53187" }, "shard0019")
```
