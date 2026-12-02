==============================

# db.hostInfo() (mongosh method)

.. method:: db.hostInfo()

   Returns a document with information about the underlying system
   that the `~bin.mongod` or `~bin.mongos` runs on. Some of the
   returned fields are only included on some platforms.

   `db.hostInfo()` provides a `~bin.mongosh` helper
   method around the `hostInfo` command. The output of
   `db.hostInfo()` on a Linux system will resemble the
   following:

   .. code-block:: javascript

      {
         "system" : {
                "currentTime" : ISODate("<timestamp>"),
                "hostname" : "<hostname>",
                "cpuAddrSize" : <number>,
                "memSizeMB" : <number>, 
                "memLimitMB" : <number>,  
                "numCores" : <number>,
                "cpuArch" : "<identifier>",
                "numaEnabled" : <boolean>
         },
         "os" : {
                "type" : "<string>",
                "name" : "<string>",
                "version" : "<string>"
         },
         "extra" : {
                "versionString" : "<string>",
                "libcVersion" : "<string>",
                "kernelVersion" : "<string>",
                "cpuFrequencyMHz" : "<string>",
                "cpuFeatures" : "<string>",
                "pageSize" : <number>,
                "numPages" : <number>,
                "maxOpenFiles" : <number>
         },
         "ok" : <return>
      }

   See :data:`hostInfo` for full documentation of the output of
   `db.hostInfo()`.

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
