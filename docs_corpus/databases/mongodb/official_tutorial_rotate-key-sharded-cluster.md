=============================================

# Rotate Keys for Self-Managed Sharded Clusters

Sharded cluster members can use `keyfiles`
to authenticate each other as memers of the same deployment.

A `keyfile` can
contain multiple keys and membership authentication is established if
at least one key is common across members. This allows for rolling
upgrade of the keys without downtime.

The following tutorial steps through the process to update, without any
downtime, the key for a sharded cluster. [#exclude-encryption-keyfile]_

> **Note:** 

   The example keys in this tutorial are for illustrative purposes
   only. Do :red:`NOT` use for your deployment. Instead, generate a
   keyfile using any method you choose (e.g. ``openssl rand -base64
   756``, etc.).

Consider a sharded cluster where each member's keyfile contains the
following key:

The following procedure updates the sharded cluster members to use a
new key:

.. [#exclude-encryption-keyfile]

   This tutorial is not applicable to the :ref:`keyfile
   <encrypt-local-key-mgmt>` used for the :doc:`MongoDB's encrypted
   storage engine </core/security-encryption-at-rest>` local key
   management. That `keyfile` can only
   contain a single key.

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

## Procedure

### 1. Modify the Keyfile to Include Old and New Keys

Modify each member's keyfile to include both the old and new keys.

> **Note:** 

   The example keys in this tutorial are for illustrative purposes
   only. Do :red:`NOT` use for your deployment. Instead, generate a
   keyfile using any method you choose (e.g. ``openssl rand -base64
   756``, etc.).

You can specify multiple key strings as a sequence of key strings (optionally 
enclosed in quotes):

### 1. Restart Each Member

Once all the keyfiles contain both the old and new keys, restart each
member one at a time.

### Config Servers

**For each secondary of the config server replica set (CSRS)**,
connect `~bin.mongosh` to the member and:

a. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

b.   Restart the member.

**For the primary**, connect `~bin.mongosh` to the member and

a. Use `rs.stepDown()` to step down the member:

   .. code-block:: javascript

      rs.stepDown()

#. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

#. Restart the member.

### Shard Replica Sets

**For each secondary member of the shard replica sets**, connect
`~bin.mongosh` to the member and:

a. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

b.   Restart the member.

**For the primary of each shard replica set**, connect
`~bin.mongosh` to the member and

a. Use `rs.stepDown()` to step down the member:

   .. code-block:: javascript

      rs.stepDown()

#. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

#. Restart the member.

### ``mongos`` Routers

**For each mongos/router instance**, connect
`~bin.mongosh` to the `~bin.mongos` instance and:

a. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

b.   Restart the member.

Once all members have been restarted, the members now accept either the
old or new key for membership authentication.

### 3. Update Keyfile Content to the New Key Only

> **Note:** 

   The example keys in this tutorial are for illustrative purposes
   only. Do :red:`NOT` use for your deployment. Instead, generate a
   keyfile using any method you choose (e.g. ``openssl rand -base64
   756``, etc.).

Modify each member's keyfile to include only the new password.

### 4. Restart Each Member

Once all the keyfiles contain the new key only, restart each member one
at a time.

### Config Servers

**For each secondary of the config server replica set (CSRS)**,
connect `~bin.mongosh` to the member and:

a. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

b.   Restart the member.

**For the primary**, connect `~bin.mongosh` to the member and

a. Use `rs.stepDown()` to step down the member:

   .. code-block:: javascript

      rs.stepDown()

#. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

#. Restart the member.

### Shard Replica Sets

**For each secondary member of the shard replica sets**, connect
`~bin.mongosh` to the member and:

a. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

b.   Restart the member.

**For the primary of each shard replica set**, connect
`~bin.mongosh` to the member and

a. Use `rs.stepDown()` to step down the member:

   .. code-block:: javascript

      rs.stepDown()

#. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

#. Restart the member.

### ``mongos`` Routers

**For each mongos/router instance**, connect
`~bin.mongosh` to the `~bin.mongos` instance and:

a. Use the `db.shutdownServer()` method to shut down the member:

   .. code-block:: javascript

      use admin
      db.shutdownServer()

b.   Restart the member.

Once all members have been restarted, the members now accept only the
new key for membership authentication.
