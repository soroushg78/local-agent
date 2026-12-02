.. _backup-sharded-lvm:

# Back Up a Sharded Cluster with File System Snapshots

## Overview

This document describes a procedure for taking a backup of all
components of a self-managed :term:`sharded cluster`. This procedure uses file 
system snapshots to capture a copy of the `~bin.mongod` instance.

> **Note:** 

   To back up a sharded cluster you **must** stop *all* writes to the cluster.

For more information on backups in MongoDB and backups of sharded
clusters in particular, see `/core/backups` and
`/administration/backup-sharded-clusters`.

## Considerations

### Transactions Across Shards

To take a backup with a file system snapshot, you must first stop the balancer,
stop writes, and stop any schema transformation operations on the cluster.

MongoDB provides backup and restore operations that can run with the balancer
and running transactions through the following services:

- `MongoDB Atlas <https://docs.atlas.mongodb.com/>`_

- `MongoDB Cloud Manager <https://docs.cloudmanager.mongodb.com/>`_
   
- `MongoDB Ops Manager <https://docs.opsmanager.mongodb.com/>`_

### Encrypted Storage Engine (MongoDB Enterprise Only)

For `encrypted storage engines` that
use ``AES256-GCM`` encryption mode, ``AES256-GCM`` requires that every
process use a unique counter block value with the key.

### Balancer

It is *essential* that you stop the :ref:`balancer
<sharding-internals-balancing>` before capturing a backup.

If the balancer is active while you capture backups, the backup
artifacts may be incomplete or have duplicate data, as :term:`chunks
<chunk>` may migrate while recording backups.

### Precision

In this procedure, you will stop the cluster balancer and take a backup
up of the :term:`config database`, and then take backups of each
shard in the cluster using a file-system snapshot tool. If you need an
exact moment-in-time snapshot of the system, you will need to stop all
writes before taking the file system snapshots; otherwise the snapshot will
only approximate a moment in time.

### Consistency

To back up a sharded cluster, you must use the `fsync` command or
`db.fsyncLock` method to stop writes on the cluster. This helps 
reduce the likelihood of inconsistencies in the backup. 

> **Note:** 

   These steps can only produce a consistent backup if they are
   followed exactly and no operations are in progress when you
   begin.

### Snapshots with Amazon EBS in a RAID 10 Configuration

If your deployment depends on Amazon's Elastic Block Storage (EBS) with
RAID configured within your instance, it is impossible to get a
consistent state across all disks using the platform's snapshot tool. As
an alternative, you can do one of the following:

- Set a `fsync` lock to flush all writes and lock the
  cluster against new writes to help reduce the likelihood of an
  inconsistent state occurring during the backup process. 

  If you choose this option see `backup-without-journaling`.

- Configure :term:`LVM` to run and hold your MongoDB data files on top of the
  RAID within your system.

  If you choose this option, perform the LVM backup operation described
  in `lvm-backup-operation`.

### Version Compatibility

This procedure requires a version of MongoDB that supports fsync
locking from :program:`mongos`.

.. |fsyncLockUnlock| replace:: the `fsync` and
   `fsyncUnlock` commands

### Stale Data

## Before You Begin

Starting in MongoDB 8.0, you can use the 
:authrole:`directShardOperations` role to perform maintenance operations 
that require you to execute commands directly against a shard.

> **Note:** 

   Running commands using the ``directShardOperations`` role can
   cause your cluster to stop working correctly and may cause data
   corruption. Only use the ``directShardOperations`` role for
   maintenance purposes or under the guidance of MongoDB support.
   Stop using the ``directShardOperations`` role when you finish
   performing maintenance operations.

## Steps

To take a self-managed backup of a sharded cluster, complete the following
steps:

.. procedure::
   :style: normal

   .. step:: Find a backup window

      Chunk migrations, resharding, and schema migration operations can cause
      inconsistencies in backups. To find a good time to perform a backup,
      monitor your application and database usage and find a time when these
      operations are unlikely to occur.

      For more information, see `sharded-schedule-backup`.

   .. step:: Stop the balancer

      To prevent chunk migrations from disrupting the backup, use
      the `sh.stopBalancer` method to stop the balancer:

      .. code-block:: javascript

         sh.stopBalancer()

      If a balancing round is currently in progress, the operation waits for
      balancing to complete.

      To verify that the balancer is stopped, use the
      `sh.getBalancerState` method:

      .. code-block:: javascript

         use config
         while( sh.isBalancerRunning().mode != "off" ) {
            print("waiting...");
            sleep(1000);
         }

   .. step:: Lock the cluster

      Writes to the database can cause backup inconsistencies. Lock your
      sharded cluster to protect the database from writes.

      To lock a sharded cluster, use the `db.fsyncLock` method on 
      :program:`mongos` and the primary :program:`mongod` of the config servers:

      .. code-block:: javascript

         db.getSiblingDB("admin").fsyncLock()

      To confirm the lock, run the following aggregation pipeline on both 
      :program:`mongos` and the primary :program:`mongod` of the config servers. 
      Ensure that the ``fysncLocked`` field returns ``true`` and
      ``fsyncUnlocked`` field returns ``false``.

      .. io-code-block::

         .. input::
            :language: javascript

            db.getSiblingDB("admin").aggregate( [
               {  $currentOp: { } },
               {  $facet: {
                  "locked": [
                     { $match: { $and: [
                        { fsyncLock: { $exists: true } }
                     ] } }],
                   "unlocked": [
                     { $match: { fsyncLock: { $exists: false } } }
                   ]
               } },
               {  $project: {
                  "fsyncLocked": { $gt: [ { $size: "$locked" }, 0 ] },
                  "fsyncUnlocked": { $gt: [ { $size: "$unlocked" }, 0 ] }
               } }
             ] )

         .. output::
            :language: json

            [ { fsyncLocked: true }, { fsyncUnlocked: false } ]

   .. step:: Back up the primary config server

      .. note::

         Backing up a `config server` backs
         up the sharded cluster's metadata. You only need to back up one
         config server, as they all hold the same data. Perform this step
         against the CSRS primary member.

      To create a filesystem snapshot of the config server, follow the
      procedure in `lvm-backup-operation`.

   .. step:: Back up the primary shards

      Perform a filesystem snapshot against the primary member of each shard,
      using the procedure found in `backup-restore-filesystem-snapshots`.

   .. step:: Unlock the cluster

      After the backup completes, you must unlock the cluster to allow writes
      to resume.

      To unlock the cluster, use the `db.fsyncUnlock` method:

      .. code-block:: bash

         db.getSibling("admin").fsyncUnlock()

      Run the following aggregation pipeline on both :program:`mongos` and
      the primary :program:`mongod` of the config servers. To confirm the
      unlock, ensure that the ``fysncLocked`` field returns ``false`` and
      ``fsyncUnlocked`` field returns ``true``.

      .. io-code-block::

         .. input::
            :language: javascript

            db.getSiblingDB("admin").aggregate( [
               {  $currentOp: { } },
               {  $facet: {
                  "locked": [
                     { $match: { $and: [
                        { fsyncLock: { $exists: true } }
                     ] } }],
                   "unlocked": [
                     { $match: { fsyncLock: { $exists: false } } }
                   ]
               } },
               { $project: {
                  "fsyncLocked": { $gt: [ { $size: "$locked" }, 0 ] },
                  "fsyncUnlocked": { $gt: [ { $size: "$unlocked" }, 0 ] }
               } }
             ] )

         .. output::
            :language: json

            [ { fsyncLocked: false }, { fsyncUnlocked: true } ]

   .. step:: Restart the balancer

      To restart the balancer, use the `sh.startBalancer` method:

      .. code-block:: javascript

         sh.startBalancer()

      To confirm that the balancer is running, use the
      `sh.getBalancerState` method:

      .. io-code-block::

         .. input::
            :language: javascript

            sh.getBalancerState()

         .. output::
            :language: javascript

            true

      The command returns ``true`` when the balancer is running.
