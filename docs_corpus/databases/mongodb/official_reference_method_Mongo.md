========================

# Mongo() (mongosh method)

## Description

.. method:: Mongo(host, {+auto-encrypt-options+}, api)

   JavaScript constructor to instantiate a database connection from
   `~bin.mongosh` or from a JavaScript file.

   The `Mongo()` method has the following parameters:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80

      * - Parameter

        - Type

        - Description

      * - ``host``

        - string or ``Mongo`` instance

        - *Optional*. Host or connection string. 
         
          The host can either be a connection string or in the form of ``<host>`` or
          ``<host><:port>``. The connection string can be in the form of
          a ``Mongo`` instance. If you specify a ``Mongo`` instance, the
          `Mongo()` constructor uses the connection string of
          the specified Mongo instance.

          If omitted, `Mongo` instantiates a connection to the
          localhost interface on the default port ``27017``.

      * - ``{+auto-encrypt-options+}``

        - document

        - *Optional*. Configuration parameters for enabling
          `security-in-use-encryption`.

          ``{+auto-encrypt-options+}`` overrides the
          existing in-use encryption configuration of
          the database connection. If omitted, `Mongo()`
          inherits the in-use encryption configuration
          of the current database connection.

          See `{+auto-encrypt-options+}` for usage and syntax 
          details.

      * - ``api``

        - document

        - *Optional*. Configuration options for enabling the       
          `Stable API`.

          See `mongo-api-options` for usage and syntax details.

.. seealso::

   `Mongo.getDB()` and `db.getMongo()`

## Compatibility

This method is available in deployments hosted in the following environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

.. _{+auto-encrypt-options+}:

## ``{+title-auto-encrypt-options+}``

The ``{+auto-encrypt-options+}`` document specifies
configuration options for `security-in-use-encryption`.
If your database connection has an existing in-use encryption configuration,
``{+auto-encrypt-options+}`` overrides that configuration. MongoDB provides two approaches
to In-Use Encryption: `manual-csfle-feature` and `qe-manual-feature-qe`. 

For example, starting `~bin.mongosh`
with client-side field level encryption command-line options enables
client-side encryption for that connection. New database connections
created using `Mongo()` inherit the encryption settings *unless*
`Mongo()` includes ``{+auto-encrypt-options+}``.

The ``{+auto-encrypt-options+}`` document has the following
syntax: 

```none
{
  "keyVaultClient" : <object>,
  "keyVaultNamespace" : "<string>",
  "kmsProviders" : <object>,
  "schemaMap" : <object>,
  "bypassAutoEncryption" : <boolean>,
  "tlsOptions": <object>,
  "encryptedFieldsMap": <object>
}
```

The ``{+auto-encrypt-options+}`` document takes the
following parameters:

.. _mongo-api-options:

## ``api``

The ``api`` parameter specifies configuration options for the 
`Stable API`. You can enable or disable optional
behavior using the following options:

.. |param| replace:: Option
.. |apiVersion| replace:: ``version``
.. |strict| replace:: ``strict``
.. |deprecation| replace:: ``deprecationErrors``

The ``api`` parameter has the following syntax:

```javascript
{ api: { version: <string>, strict: <boolean>, deprecationErrors: <boolean> } }
```

## Examples

### Connect to a MongoDB Cluster

The following operation creates a new connection object from within a
`~bin.mongosh` session:

```javascript
cluster = Mongo("mongodb://mymongo.example.net:27017/?replicaSet=myMongoCluster")
```

Issue operations against the ``cluster`` object to interact with the
``mymongo.example.net:27017`` cluster:

```javascript
myDB = cluster.getDB("myDB"); //returns the database object
myColl = myDB.getCollection("myColl"); // returns the collection object
```

.. _mongo-connection-client-side-encryption-enabled:

### Connect to a Cluster with Client-Side Encryption Enabled

.. procedure::
   :style: normal

   .. step:: Start mongosh

      Start the ``mongosh`` client.
    
      .. code-block:: bash

         mongosh --nodb

   .. step:: Generate Your Key

      To configure client-side field level encryption for a locally 
      managed key, generate a base64-encoded 96-byte string with no line 
      breaks.

      .. code-block:: javascript

         const TEST_LOCAL_KEY = require("crypto").randomBytes(96).toString("base64")

   .. step:: Create the Client-Side Field Level Encryption Options
   
      Create the client-side field level encryption options using the
      generated local key string:

      .. code-block:: javascript
         :emphasize-lines: 5

          let autoEncryptionOpts = {
            "keyVaultNamespace" : "encryption.__dataKeys",
            "kmsProviders" : {
              "local" : {
                "key" : BinData(0, TEST_LOCAL_KEY)
              }
            }
          }

   .. step:: Create Your Encrypted Client

      Use the `Mongo()` constructor with the client-side field level 
      encryption options configured to create a database connection. Replace 
      the ``mongodb://myMongo.example.net`` URI with the :ref:`connection 
      string URI <mongodb-uri>` of the target cluster.

      .. code-block:: javascript
         :emphasize-lines: 2
          
         encryptedClient = Mongo( 
           "mongodb://myMongo.example.net:27017/?replSetName=myMongo", 
            autoEncryptionOpts
         )

Issue operations against the ``cluster`` object to interact with the
``mymongo.example.net:27017`` cluster and perform explicit encryption:

```javascript
// returns the database object
myDB = cluster.getDB("myDB");

// returns the collection object
myColl = myDB.getCollection("myColl");

// returns object for managing data encryption keys
keyVault = cluster.getKeyVault();

// returns object for explicit encryption/decryption
clientEncryption = cluster.getClientEncryption();
```

See `in-use-encryption-methods` for
a complete list of client-side field level encryption methods.

.. _mongo-connection-automatic-client-side-encryption-enabled:

### Connect to a Cluster with Automatic Client-Side Encryption Enabled

To configure client-side field level encryption for a locally managed
key:

- generate a base64-encoded 96-byte string with no line breaks
- use `mongosh` to load the key

```bash
export TEST_LOCAL_KEY=$(echo "$(head -c 96 /dev/urandom | base64 | tr -d '\n')")

mongosh --nodb
```

The following operation creates a new connection object from within a
`~bin.mongosh` session. The
`{+auto-encrypt-options+}` option specifies
the required options for enabling :ref:`automatic client-side encryption
<field-level-encryption-automatic>` on the ``hr.employees`` collection:

```javascript
var autoEncryptionOpts = {
  "keyVaultNamespace" : "encryption.__dataKeys",
  "kmsProviders" : {
    "local" : {
      "key" : BinData(0, process.env["TEST_LOCAL_KEY"])
    }
  },
  schemaMap : {
    "hr.employees" : {
      "bsonType": "object",
      "properties" : {
        "taxid" : {
          "encrypt" : {
            "keyId" : [UUID("bffb361b-30d3-42c0-b7a4-d24a272b72e3")],
            "bsonType" : "string",
            "algorithm" : "AEAD_AES_256_CBC_HMAC_SHA_512-Random"
          }
        },
        "taxid-short": {
          "encrypt": {
            "keyId": [UUID("33408ee9-e499-43f9-89fe-5f8533870617")],
            "algorithm": "AEAD_AES_256_CBC_HMAC_SHA_512-Deterministic",
            "bsonType": "string"
          }
        }
      }
    }
  }
}

cluster = Mongo(
  "mongodb://mymongo.example.net:27017/?replicaSet=myMongoCluster",
  autoEncryptionOpts
)
```

Issue operations against the ``cluster`` object to interact with the
``mymongo.example.net:27017`` cluster and utilize automatic encryption:

```javascript
// returns the database object
myDB = cluster.getDB("myDB");

// returns the collection object
myColl = myDB.getCollection("myColl");

myColl.insertOne(
  {
    "name" : "J Doe",
    "taxid" : "123-45-6789",
    "taxid-short" : "6789"
  }
)
```

The specified automatic encryption rules encrypt the ``taxid`` and
``taxid-short`` fields using the specified data encryption key and
algorithm. Only clients configured for the correct KMS *and* access to
the specified data encryption key can decrypt the field.

The following operation creates a new connection object from within a
`~bin.mongosh` session. The ``mongo.tlsOptions`` option enables
a connection using KMIP as the KMS provider:

```javascript
var csfleConnection = {
  keyVaultNamespace: "encryption.__keyVault",
  kmsProviders: { kmip: { endpoint: "kmip.example.com:123" } },
  tlsOptions: { kmip: { tlsCertificateKeyFile: "/path/to/client/cert-and-key-bundle.pem" } }
}

cluster = Mongo(
  "mongodb://mymongo.example.net:27017/?replicaSet=myMongoCluster",
  csfleConnection
);
```

See `in-use-encryption-methods` for
a complete list of client-side field level encryption methods.

### Connect to a Cluster with the Stable API Enabled

The following operation creates a new connection object from within a
`~bin.mongosh` session. The `mongo-api-options` option 
enables Stable API V1 and specifies that you cannot 
run deprecated command or commands outside of the Stable API.

```javascript
cluster = Mongo(
  "mongodb://mymongo.example.net:27017/?replicaSet=myMongoCluster", 
   null, 
   { api: { version: "1", strict: true, deprecationErrors: true } }
)
```

To interact with the ``mymongo.example.net:27017`` cluster, issue
operations against the ``cluster`` object. For a full list of Stable API
commands, see :ref:`<api-v1-command-list>`.
