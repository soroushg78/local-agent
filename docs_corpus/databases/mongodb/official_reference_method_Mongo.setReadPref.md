====================================

# Mongo.setReadPref() (mongosh method)

## Definition

.. method:: Mongo.setReadPref(mode, tagSet)

   Call the `~Mongo.setReadPref()` method on a :method:`Mongo
   <db.getMongo()>` connection object to control how the client will
   route all queries to members of the replica set. [#specificqueries]_

   .. note::

      You must call `Mongo.setReadPref()` on the connection object
      before retrieving documents using that connection to use that read
      preference.

.. [#specificqueries]

   To apply a read preference for a specific query or queries, you can
   apply `cursor.readPref()` to a cursor before iteration. See
   `cursor.readPref()` for details.
   

### Parameters

`Mongo.setReadPref()` does not support the
`replica-set-read-preference-max-staleness` option for read
preference.

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Behavior

``Mongo.setReadPref()`` has the following behavior.

### Interaction with db.runCommand()

Starting in mongosh 2.0, `db.runCommand()` ignores any global
read preferences added through the connection string or by using the 
``Mongo.setReadPref()`` method. To specify the desired read preference, 
use the ``options`` argument when calling ``db.runCommand()``.
      

## Examples

.. _allow-reads-from-secondaries:

### Specify Read Preference Mode

The following operation sets the read preference :ref:`mode
<mongo-setReadPref-mode>` to target the read to a secondary member.
This implicitly allows reads from secondaries.

```javascript
db.getMongo().setReadPref('secondary')
```

However, if called while connected to the primary using ``mongosh``, the 
above command does not route queries to a secondary. 

### Specify Read Preference Tag Set

To target secondaries with specific tags, include both the :ref:`mode
<mongo-setReadPref-mode>` and the `tagSet`
array:

```javascript
db.getMongo().setReadPref(
   "secondary",
   [
      { "datacenter": "B" },    // First, try matching by the datacenter tag
      { "region": "West"},      // If not found, then try matching by the region tag
      { }                       // If not found, then use the empty document to match all eligible members
   ]
)
```

During the secondary selection process, MongoDB tries to find secondary
members with the ``datacenter: "B"`` tag first.

- If found, MongoDB limits the eligible secondaries to those with the
  ``datacenter: "B"`` tag and ignores the remaining tags. 
  
- If none are found, then, MongoDB tries to find secondary members with
  the ``"region": "West"`` tag. 

  - If found, MongoDB limits the eligible secondaries to those with the
    ``"region": "West"`` tag.

  - If none are found, MongoDB uses any eligible secondaries.

See `read-pref-order-matching` for details.

.. seealso::

   `/tutorial/configure-replica-set-tag-sets`
