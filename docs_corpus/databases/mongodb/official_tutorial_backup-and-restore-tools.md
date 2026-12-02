.. _manual-tutorial-backup-and-restore:

# Back Up and Restore with MongoDB Tools

                 

This tutorial covers creating backups and restoring data using
`~bin.mongodump` and `~bin.mongorestore`.

To restore a backup of your self-hosted deployment
to a managed `{+atlas+} deployment
<https://www.mongodb.com/docs/atlas>`__,
see :atlas:`Seed with mongorestore </import/mongorestore/>`.

## Considerations

.. _binary-bson-dumps:

### Deployments

The `~bin.mongorestore` and `~bin.mongodump` utilities 
work with `BSON` data dumps, and are 
useful for creating backups of small deployments. For resilient and 
non-disruptive backups, use `file system snapshots`
or block-level disk snapshots with  
:atlas:`Cloud Backups </backup/cloud-backup/overview>` from {+atlas+}.

> **Note:** Back Up Sharded Clusters with {+atlas+}

   .. include:: /includes/extracts/sharded-clusters-backup-restore-mongodump-mongorestore-restriction.rst

### Performance Impacts

.. _considerations-output-format:

### Output Format

`~bin.mongorestore` and `~bin.mongodump` can output data
to an archive file, which is a single-file alternative to multiple BSON
files. Archive files are special-purpose formats that support
non-contiguous file writes. They enable concurrent backups from MongoDB
and restores to MongoDB. Archive files also optimize disk I/O during
backup and restore.

You can also write archive files to standard output (``stdout``).
Writing to standard output enables data migration over networks,
reduced disk I/O, and concurrency gains in both MongoDB tools and
your storage engine.

For more information on archive files, see the
:option:`--archive <mongodump --archive>` option. 

### Stale Backups

.. _backup-mongodump:
.. _backup-and-restore-tools:

## Procedures

### Back Up a Database with ``mongodump``

The `~bin.mongodump` utility backs up data by connecting to
a running `~bin.mongod`. It can back up an entire server,
database, or collection, or use a query to back up part of a
collection. ``mongodump`` excludes the content of the ``local``
database from its output.

Without any arguments, ``mongodump`` connects to the MongoDB instance
on the local system on port ``27017`` and creates a database backup
named ``dump/`` in the current directory:

```bash
mongodump
```

To specify the host and port, use one of the following:

- Specify the ``--uri`` string using an
  `SRV` or
  `standard`
  connection string:

  .. code-block:: bash
     :copyable: false

     mongodump --uri="mongodb+srv://username:password@cluster0.example.mongodb.net" <additional_options>

- Specify the hostname and port in ``--host``:

  .. code-block:: bash
     :copyable: false

     mongodump --host="mongodb0.example.com:27017" <additional_options>

- Specify ``--host`` and ``--port`` separately:

  .. code-block:: bash
     :copyable: false

     mongodump --host="mongodb0.example.com" --port=27017 <additional_options>

To specify a different output directory, use
:option:`--out <mongodump.--out>` (or ``-o``):

```bash
mongodump --out=/opt/backup/mongodump-1
```

To limit the dump to a specific database or collection, use
:option:`--db <mongodump.--db>` and
:option:`--collection <mongodump.--collection>`:

```none
mongodump --collection=myCollection --db=test
```

This creates a dump of ``myCollection`` from the ``test`` database
in a :file:`dump/` subdirectory of the current directory.

``mongodump`` overwrites existing files in the output folder
(default: ``dump/``). Before running it multiple times, back up or
rename the output folder.

### Required Access

To run `~bin.mongodump` against a MongoDB deployment that has
`access control` enabled, you must have
privileges that grant :authaction:`find` action for each database to
back up. The built-in :authrole:`backup` role provides the required
privileges to perform backup of any and all databases.

The :authrole:`backup` role provides additional privileges to back
up the :data:`system.profile <<database>.system.profile>`
collection that exists when running with :ref:`database profiling
<database-profiling>`.

.. _backup-from-non-local:

### Specify Host and Port

Use :option:`--host <mongodump.--host>` and
:option:`--port <mongodump.--port>` to connect to a remote instance:

```bash
mongodump \
   --host=mongodb1.example.net \
   --port=3017 \
   --username=user \
   --password="pass" \
   --out=/opt/backup/mongodump-1
```

Specify username and password on any ``mongodump`` command to
authenticate.

### Create Backups Using Oplogs

The :option:`--oplog <mongodump.--oplog>` option collects
:term:`oplog` entries during the backup so you can restore the
database to its state at the moment the backup completed.

With ``--oplog``, ``mongodump`` copies all data from the source
database and all oplog entries from the beginning to the end of the
backup. Use this in conjunction with
:option:`mongorestore --oplogReplay <mongorestore.--oplogReplay>` to
restore a backup that reflects the exact moment ``mongodump``
completed.

.. _backup-restore-dump:

### Restore a Database with ``mongorestore``

The `~bin.mongorestore` utility restores a binary backup
created by ``mongodump`` by connecting to a running ``mongod``
directly. By default, ``mongorestore`` looks for a database backup
in the :file:`dump/` directory and can restore an entire backup or
a subset.

.. note ::

   All MongoDB collections have
   :abbr:`UUIDs (Universally unique identifiers)` by default. When
   MongoDB restores collections, the restored collections retain their
   original UUIDs. When restoring a collection where no UUID was
   present, MongoDB generates a UUID for the restored collection. 

   For more information on collection UUIDs, see :ref:`<collections>`.

To connect ``mongorestore`` to an active ``mongod``:

```bash
mongorestore --uri <connection string> <path to the backup>
```

For example, to restore from a directory:

```bash
mongorestore /opt/backup/mongodump-1
```

This restores the backup to the ``mongod`` instance on
``localhost:27017``.

### Access Control

To restore data to a deployment that has :doc:`access control
</core/authorization>` enabled, the :authrole:`restore` role provides
the necessary privileges *if* the data does not include
:data:`system.profile <<database>.system.profile>` collection data
and you run ``mongorestore`` without the ``--oplogReplay`` option.

.. COMMENT: Additional privileges needed

You need additional privileges if the backup data includes
:data:`system.profile <<database>.system.profile>` collection data
or you run with :option:`--oplogReplay
<mongorestore.--oplogReplay>`:

.. COMMENT per the following commit, choosing the anyAction/anyResource
   over the __system role.
   https://github.com/mongodb/docs/commit/237c44cd3b6e4b7dbe0c9077b7571c8b7ec5d7a5

### Specify Host and Port

By default, ``mongorestore`` connects to ``localhost:27017``. To
restore to a different host or port, use ``--host`` and ``--port``:

```bash
mongorestore --host=mongodb1.example.net --port=3017
```

To authenticate, include
:option:`--username <mongorestore.--username>` and
:option:`--authenticationDatabase
<mongorestore.--authenticationDatabase>`. Omit
:option:`--password <mongorestore.--password>` to have
``mongorestore`` prompt for the password:

```bash
mongorestore \
   --host=mongodb1.example.net \
   --port=3017 \
   --username=user \
   --authenticationDatabase=admin \
   /opt/backup/mongodump-1
```

.. _backup-restore-oplogreplay:

### Use an Oplog File to Restore Data

To capture writes that occur while ``mongodump`` is running, use
``--oplog``. ``mongodump`` creates an ``oplog.bson`` file with oplog
entries for each write during the run. Apply those operations with
``--oplogReplay`` when restoring.

For examples, see `mongodump-examples` and
`mongorestore-examples`.

``mongorestore --oplogReplay`` restores all data from ``oplog.bson``
but does not support restoring to an arbitrary point in time. Use it
to ensure the restored data reflects any writes that occurred during
the ``mongodump --oplog`` run.

> **Note:** 

   ``--oplog`` is intended for use with replica sets. For sharded
   clusters, including replica sets that are part of a sharded
   environment, see `backup-sharded-dumps`.

Use :option:`--drop <mongorestore.--drop>` to drop each collection before
restoring.
