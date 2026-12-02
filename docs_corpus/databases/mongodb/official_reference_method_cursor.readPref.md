==================================

# cursor.readPref() (mongosh method)

## Definition

.. method:: cursor.readPref(mode, tagSet)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Append `~cursor.readPref()` to a cursor to
   control how the client routes the query to members
   of the replica set.

   .. note::

      You must apply `~cursor.readPref()` to the cursor before retrieving
      any documents from the database.

### Parameters

`~cursor.readPref()` does not support the
`replica-set-read-preference-max-staleness` option for read
preference.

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

## Examples

### Specify Read Preference Mode

The following operation uses the read preference :ref:`mode
<cursor-readpref-mode>` to target the read to a secondary member.

```javascript
db.collection.find({ }).readPref( "secondary")
```

### Specify Read Preference Tag Set

To target secondaries with specific tags, include both the :ref:`mode
<cursor-readpref-mode>` and the `tagSet`
array:

```javascript
db.collection.find({ }).readPref( 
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
