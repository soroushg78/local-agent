.. _backup-methods:

# Backup Methods for a Self-Managed Deployment

When deploying MongoDB in production, have a backup and restore strategy to protect
against data loss.

.. |page-topic| replace:: backup methods
.. |link-topic-ing| replace:: Backup Methods
.. |atlas-url| replace:: :atlas:`Back Up, Restore, and Archive Data </backup-restore-cluster>`

This page covers |page-topic| for :term:`self-managed` 
deployments.

To learn more about |link-topic-ing| for deployments hosted in MongoDB
Atlas, see |atlas-url|.

## Back Up with |MMS| or Ops Manager

|MMS| is a hosted backup, monitoring, and automation service for
MongoDB. |mms-home| supports backing up and restoring
:term:`replica sets <replica set>` and :term:`sharded clusters <sharded
cluster>` from a graphical user interface.

.. _backup-with-mms:

### |MMS|

> **Note:** 

   To back up your replica sets and sharded clusters using |MMS|, 
   you must be using MongoDB Enterprise Server. 
   For more information, see `install-mdb-enterprise`.

|MMS| backs up replica sets and sharded clusters by reading
:term:`oplog` data from your MongoDB deployment. |MMS| creates snapshots
at set intervals and offers point-in-time recovery.

> **Note:** 
   Sharded cluster snapshots are difficult to achieve with other MongoDB
   backup methods.

To get started with |MMS| Backup, sign up for |mms-home|. For
documentation on |MMS|, see the |mms-docs|.

.. |mms-home| replace:: `MongoDB Cloud Manager <https://www.mongodb.com/products/tools/cloud-manager>`__
.. |mms-docs| replace:: :mms-docs:`MongoDB Cloud Manager documentation </>`
.. |MMS| replace:: MongoDB Cloud Manager
.. |atlas| replace:: MongoDB Atlas
.. |opsmgr| replace:: Ops Manager

.. _backup-with-mms-onprem:

### Ops Manager

With Ops Manager, MongoDB subscribers can install and run the same
backup software as |MMS| on their own infrastructure. Ops Manager is
available with Enterprise Advanced subscriptions.

For more information about Ops Manager, see the `MongoDB Enterprise
Advanced
<https://www.mongodb.com/products/mongodb-enterprise-advanced>`_ page
and the :opsmgr:`Ops Manager Manual </>`.

.. _backup-with-file-copies:

## Back Up by Copying Underlying Data Files

> **Note:** Considerations for Encrypted Storage Engines using AES256-GCM 

   .. include:: /includes/fact-aes256-backups.rst

If using filesystem-based backups for MongoDB Enterprise, use the
"hot" backup feature.

### Back Up with Filesystem Snapshots

If the volume where MongoDB stores its data files supports point-in-time
snapshots, use those snapshots to create backups at an exact moment in
time. File system snapshots are an operating system volume manager
feature and are not specific to MongoDB. The operating system takes a
snapshot of the volume to use as a baseline for backup. The mechanics of 
snapshots depend on the underlying storage system. For example, on Linux, 
the Logical Volume Manager (LVM) can create snapshots. Similarly, 
Amazon's EBS storage system for EC2 supports snapshots.

To get a correct snapshot of a running `~bin.mongod` process, you
must have journaling enabled and the journal must reside on the same
logical volume as the other MongoDB data files.

To get a consistent snapshot of a :term:`sharded cluster`, you must
disable the balancer and capture a snapshot from every shard as well as a
config server at approximately the same moment in time.
To backup sharded clusters, see `backup-sharded-dumps`.

For more information, see the
`/tutorial/backup-with-filesystem-snapshots` and
`/tutorial/backup-sharded-cluster-with-filesystem-snapshots` for
complete instructions on using LVM to create snapshots.

### Back Up with ``cp`` or ``rsync``

If your storage system does not support snapshots, you can copy the
files directly using ``cp``, ``rsync``, or a similar tool. Since
copying multiple files is not an atomic operation, you must stop all
writes to the `~bin.mongod` before copying the files.

Backups produced by copying the underlying data do not support point
in time recovery for :term:`replica sets <replica set>` and are difficult to manage for
larger sharded clusters. Additionally, these backups are larger
because they include the indexes and duplicate underlying storage
padding and fragmentation. `~bin.mongodump`, by contrast, creates
smaller backups.

.. _backup-with-mongodump:

## Back Up with ``mongodump``

`~bin.mongodump` and `~bin.mongorestore` are
tools for backing up and restoring small MongoDB deployments. To learn
more, see `manual-tutorial-backup-and-restore`.

To backup sharded clusters, see `backup-sharded-dumps`.

## Compare Backup Methods

The following table compares backup methods for on-premises deployments.

.. toctree::
   :titlesonly:
   :hidden:

   Use Snapshots </tutorial/backup-with-filesystem-snapshots>
   Use MongoDB Tools </tutorial/backup-and-restore-tools>
   Restore Replica Set </tutorial/restore-replica-set-from-backup>
   Restore Sharded Clusters </administration/backup-sharded-clusters>
   Recover Standalone </tutorial/recover-data-following-unexpected-shutdown>
   Troubleshoot Backup and Restore Failures </troubleshooting/backup-restore-failures>
