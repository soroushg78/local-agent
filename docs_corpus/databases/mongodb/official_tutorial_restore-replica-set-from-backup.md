=======================================================

# Restore a Self-Managed Replica Set from MongoDB Backups

This procedure outlines the process for taking MongoDB data and
restoring that data into a new :term:`replica set`. Use this approach
for seeding test deployments from production backups or as part
of disaster recovery.

> **Note:** 
   You *cannot* restore a single data set to three new `~bin.mongod`
   instances and **then** create a replica set. If you copy the data set
   to each `~bin.mongod` instance and then create the replica set,
   MongoDB will force the secondaries to perform an :term:`initial
   sync`. The procedures in this document describe the correct and
   efficient ways to deploy a restored replica set.

You can also use `~bin.mongorestore` to restore database files
using data created with `~bin.mongodump`. See
`/tutorial/backup-and-restore-tools` for more information.

## Considerations

## Restore Database into a Single Node Replica Set

.. |mms-home| replace:: `MongoDB Cloud Manager <https://www.mongodb.com/products/tools/cloud-manager>`__
.. |mms-docs| replace:: :mms-docs:`MongoDB Cloud Manager documentation </>`
.. |MMS| replace:: MongoDB Cloud Manager
.. |atlas| replace:: MongoDB Atlas
.. |opsmgr| replace:: Ops Manager

.. _restore-add-members:

## Add Members to the Replica Set

MongoDB provides two options for restoring secondary members of a
replica set:

- `Manually copy the database files`
  to each data directory.

- `Allow initial sync` to distribute
  data automatically.

> **Note:** 

   If your database is large, initial sync can take a long time to
   complete. For large databases, it might be preferable to copy the
   database files onto each host.

.. _restore-rs-copy-db-files:

### Copy Database Files and Restart :binary:`~bin.mongod` Instance

Use the following sequence of operations to "seed" additional members
of the replica set with the restored data by copying MongoDB data
files directly.

.. _restore-rs-initial-sync:

### Update Secondaries using Initial Sync

Use the following sequence of operations to "seed" additional members
of the replica set with the restored data using the default :ref:`initial
sync <replica-set-initial-sync>` operation.
