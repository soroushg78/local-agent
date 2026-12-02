=================================

# cursor.explain() (mongosh method)

## Definition

.. method:: cursor.explain(verbosity)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Provides information on the query plan for the
   `db.collection.find()` method.

   The ``explain()`` method has the following form:

   .. code-block:: javascript

      db.collection.find().explain()

   The ``explain()`` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 10 10 80
   
      * - Parameter
        - Necessity
        - Type
        - Description
   
      * - ``verbose``
        - Optional
        - String
        - Determines the amount of information to include in the explain
          output. The possible verbosity modes are:
          
          - ``allPlansExecution``
          - ``executionStats``
          - ``queryPlanner`` (*Default*)
          
          For backwards compatibility with earlier versions of
          ``explain()``, MongoDB interprets ``true`` as
          ``allPlansExecution`` and ``false`` as ``queryPlanner``.
          
          For more information on the modes, see
          `explain-cursor-method-verbosity`.

   The `~cursor.explain()` method returns a document with the
   query plan and, optionally, the execution statistics.

> **Note:** 

   ``cursor.explain()`` defaults to ``queryPlanner``, unlike
   the `explain` command, which defaults to
   ``allPlansExecution``.

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command is supported in all {+atlas+} clusters.
   For information on Atlas support for all commands, see 
   :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Required Access

To use ``explain``, you must have permission to run the underlying
command.

## Behavior

> **Note:** 

   Using ``explain`` ignores all existing plan cache entries and prevents 
   the MongoDB query planner from creating a new plan cache entry.

.. _explain-cursor-method-verbosity:

### Verbosity Modes

The behavior of `cursor.explain()` and the amount of
information returned depend on the ``verbosity`` mode.

.. |explain| replace:: `cursor.explain()`
.. |operation| replace:: method

.. _explain-cursor-method-queryPlanner:

### ``queryPlanner`` Mode

By default, `cursor.explain()` runs in ``queryPlanner``
verbosity mode.

MongoDB runs the `query optimizer` to choose
the winning plan for the operation under evaluation. |explain| returns
the :data:`~explain.queryPlanner` information for the evaluated
|operation|.

.. _explain-cursor-method-executionStats:

### ``executionStats`` Mode

MongoDB runs the `query optimizer` to choose
the winning plan, executes the winning plan to completion, and returns
statistics describing the execution of the winning plan.

.. start-explain-write

For write operations, |explain| returns information about
the update or delete operations that *would* be performed, but does
*not* apply the modifications to the database.

.. end-explain-write

|explain| returns the :data:`~explain.queryPlanner` and
:data:`~explain.executionStats` information for the evaluated
|operation|. However, :data:`~explain.executionStats` does not
provide query execution information for the rejected plans.

   :end-before: start-explain-write

MongoDB runs the `query optimizer` to choose
the winning plan, executes the winning plan to completion, and returns
statistics describing the execution of the winning plan.

.. start-explain-write

For write operations, |explain| returns information about
the update or delete operations that *would* be performed, but does
*not* apply the modifications to the database.

.. end-explain-write

|explain| returns the :data:`~explain.queryPlanner` and
:data:`~explain.executionStats` information for the evaluated
|operation|. However, :data:`~explain.executionStats` does not
provide query execution information for the rejected plans.

   :start-after: end-explain-write

.. _explain-cursor-method-allPlansExecution:

### ``allPlansExecution`` Mode

MongoDB runs the :doc:`query optimizer
</core/query-plans>` to choose the winning plan and executes the
winning plan to completion. In ``"allPlansExecution"`` mode, MongoDB
returns statistics describing the execution of the winning plan as well
as statistics for the other candidate plans captured during :ref:`plan
selection <query-plans-query-optimization>`.

.. start-explain-write

For write operations, |explain| returns information about
the update or delete operations that *would* be performed, but does
*not* apply the modifications to the database.

.. end-explain-write

|explain| returns the :data:`~explain.queryPlanner` and
:data:`~explain.executionStats` information for the evaluated
|operation|. The :data:`~explain.executionStats` includes the
*completed* query execution information for the *winning plan*.

If the query optimizer considered more than one plan,
:data:`~explain.executionStats` information also includes the *partial*
execution information captured during the :ref:`plan selection phase
<query-plans-query-optimization>` for both the winning and rejected
candidate plans.

   :end-before: start-explain-write

MongoDB runs the :doc:`query optimizer
</core/query-plans>` to choose the winning plan and executes the
winning plan to completion. In ``"allPlansExecution"`` mode, MongoDB
returns statistics describing the execution of the winning plan as well
as statistics for the other candidate plans captured during :ref:`plan
selection <query-plans-query-optimization>`.

.. start-explain-write

For write operations, |explain| returns information about
the update or delete operations that *would* be performed, but does
*not* apply the modifications to the database.

.. end-explain-write

|explain| returns the :data:`~explain.queryPlanner` and
:data:`~explain.executionStats` information for the evaluated
|operation|. The :data:`~explain.executionStats` includes the
*completed* query execution information for the *winning plan*.

If the query optimizer considered more than one plan,
:data:`~explain.executionStats` information also includes the *partial*
execution information captured during the :ref:`plan selection phase
<query-plans-query-optimization>` for both the winning and rejected
candidate plans.

   :start-after: end-explain-write

### ``db.collection.explain().find()``

`db.collection.explain().find()` is similar to
`db.collection.find().explain()` with the
following key differences:

- The `db.collection.explain().find()` construct allows for the
  additional chaining of query modifiers. For list of query modifiers,
  see `db.collection.explain().find().help()`.

- The `db.collection.find().explain()` returns
  the ``explain()`` information on the query plan.
  

See `db.collection.explain()` for more information.

### Sharded Clusters

.. versionadded:: 8.3

If you run ``cursor.explain()`` against a database that does not exist on a
sharded cluster, the execution stage reaches the end-of-stream and the operation
does not create the database. For more information on end-of-stream execution
stats, see :data:`explain.executionStats.executionStages.isEOF`. 

.. _explain-cursor-method-output:

## Output

|explain| operations can return information regarding:

- ``explainVersion``, the output format version (for example, ``"1"``).

- ``command``, which details the command being explained.

- ``queryShapeHash``, starting in MongoDB 8.0, which is a hexadecimal
  string with the hash of a :term:`query shape`. For details, see
  `query-shapes`, `explain-output-query-shape-hash`, and
  :data:`explain.queryShapeHash`.

- `queryPlanner`, which details the plan selected by the
  `query optimizer` and lists the rejected
  plans.

- `executionStats`, which details the execution of the winning
  plan and the rejected plans.

- `serverInfo`, which provides information on the
  MongoDB instance.

- ``serverParameters``, which details internal parameters.

The verbosity mode (i.e. ``queryPlanner``, ``executionStats``,
``allPlansExecution``) determines whether the results include
`executionStats` and whether `executionStats` includes data
captured during `plan selection`.

Explain output is limited by the maximum :limit:`Nested Depth for BSON
Documents`, which is 100 levels of nesting. Explain output that exceeds
the limit is truncated.

For details on the output, see `/reference/explain-results`.

## Example

The following example runs `cursor.explain()` in
`"executionStats"` verbosity mode
to return the query planning and execution information for the
specified `db.collection.find()` operation:

```javascript
db.products.find(
   { quantity: { $gt: 50 }, category: "apparel" }
).explain("executionStats")
```
