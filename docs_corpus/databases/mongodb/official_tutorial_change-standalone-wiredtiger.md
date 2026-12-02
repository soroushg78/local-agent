==============================================

# Change a Self-Managed Standalone to WiredTiger

> **Note:** 

   You must upgrade to WiredTiger. MongoDB removed the deprecated MMAPv1 storage 
   engine in version 4.2. 

Use this tutorial to change the storage engine of a :term:`standalone`
MongoDB instance to `WiredTiger`.

## Considerations

### ``mongodump`` and ``mongorestore``

This tutorial uses the `~bin.mongodump` and
`~bin.mongorestore` utilities to export and import data.

- Ensure that these MongoDB package components are installed and
  updated on your system.

- Make sure you have sufficient drive space available for the
  `~bin.mongodump` export file and the data files of your new
  `~bin.mongod` instance running with WiredTiger.

### Default Bind to Localhost

MongoDB binaries, `~bin.mongod` and
`~bin.mongos`, bind to ``localhost`` by default.

The tutorial runs `~bin.mongodump` and
`~bin.mongorestore` from the same host as the
`~bin.mongod` they are connecting to. If run remotely,
`~bin.mongodump` and `~bin.mongorestore` must specify
the ip address or the associated hostname in order to connect to the
`~bin.mongod`.

### XFS and WiredTiger

With the WiredTiger storage engine, using XFS for data bearing nodes is
recommended on Linux. For more information, see
`prod-notes-linux-file-system`.

### MMAPv1 Only Restrictions

Once upgraded to WiredTiger, your WiredTiger deployment is **not**
subject to the following MMAPv1-only restrictions:

## Procedure
