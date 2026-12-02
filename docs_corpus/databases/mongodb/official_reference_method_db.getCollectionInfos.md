========================================

# db.getCollectionInfos() (mongosh method)

## Definition

.. method:: db.getCollectionInfos(filter, options)

   Returns an array of documents that contain collection or :ref:`view
   <views-landing-page>` information, such as name and options, for the
   current database. The results depend on the user's privilege. For
   details, see `db.getCollectionInfo-access-control`.

   The ``db.getCollectionInfos()`` helper wraps the
   `listCollections` command.

## Syntax

The ``db.getCollectionInfos()`` method has the following 
parameters:

  :header-rows: 1
  :widths: 20 20 80

  * - Parameter
    - Type
    - Description

  * - ``filter``
    - document
    - Optional. A query predicate to filter the list of collections.
      
      You can specify a query predicate on any of the :ref:`fields
      returned <list-collection-output>` by ``db.getCollectionInfos()``.
  
  * - ``options``
    - document
    - Optional. A document that specifies additional options for the
      command. For a list of available options, see
      `dbCollectionInfos-options`.

.. _dbCollectionInfos-options:

### Options

You can specify the following options in the ``options`` document of a
``db.getCollectionInfos()`` command:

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

.. _db.getCollectionInfo-access-control:

## Required Access

### ``show collections``

## Behavior

### Client Disconnection

.. |operation| replace:: `db.getCollectionInfos()`

### Replica Set Member State Restriction

.. |operations| replace:: `listCollections`

## Examples

### Return Information for All Collections in a Database

The following returns information for all collections in the
``example`` database:

```javascript
.. input::
   :language: javascript

   use example
   db.getCollectionInfos()

.. output::
   :language: javascript

      [
         {
            "name" : "employees",
            "type" : "collection",
            "options" : {
               "flags" : 1,
               "validator" : {
                  "$or" : [
                     {
                        "phone" : {
                           "$exists" : true
                        }
                     },
                     {
                        "email" : {
                           "$exists" : true
                        }
                     }
                  ]
               }
            },
            "info" : {
               "readOnly" : false,
               "uuid" : UUID("222e18ca-4a10-4a42-a8fe-c39255cc4c55")
            },
            "idIndex" : {
               "v" : 2,
               "key" : {
                  "_id" : 1
               },
               "name" : "_id_",
               "ns" : "example.employees"
            }
         },
         {
            "name" : "products",
            "type" : "collection",
            "options" : {
               "flags" : 1
            },
            "info" : {
               "readOnly" : false,
               "uuid" : UUID("1bc898b2-3b91-45e4-9d8b-0be462d5a157")
            },
            "idIndex" : {
               "v" : 2,
               "key" : {
                  "_id" : 1
               },
               "name" : "_id_",
               "ns" : "example.products"
            }
         },
         {
            "name" : "mylogs",
            "type" : "collection",
            "options" : {
               "capped" : true,
               "size" : 256
            },
            "info" : {
               "readOnly" : true,
               "uuid" : UUID("8e62116d-b6a0-490a-808c-258ccb7ea947")
            },
            "idIndex" : {
               "v" : 2,
               "key" : {
                  "_id" : 1
               },
               "name" : "_id_",
               "ns" : "example.mylogs"
            }
         }
      ]
```

.. _dbCollectionInfos-example-nameOnly:

### Return Only Collection Names

To return only the names of collections in the current database,
specify the ``nameOnly: true`` option. For example:

```javascript
.. input::
   :language: javascript

   use example
   db.getCollectionInfos( {}, { nameOnly: true } )

.. output::
   :language: javascript

   [
     { name: 'products', type: 'collection' },
     { name: 'weather', type: 'timeseries' },
     { name: 'system.views', type: 'collection' },
     { name: 'sales', type: 'collection' }
   ]
```

### Return Information for a Specific Collection

To request collection information for a specific collection, specify the
collection name in the filter document. The following example returns an
array with a single document that details the collection information for
the ``employees`` collection in the ``example`` database.

```javascript
.. input::
   :language: javascript

   use example
   db.getCollectionInfos( { name: "employees" } )

.. output::
   :language: javascript

   [
      {
         "name" : "employees",
         "type" : "collection",
         "options" : {
            "flags" : 1,
            "validator" : {
               "$or" : [
                  {
                     "phone" : {
                        "$exists" : true
                     }
                  },
                  {
                     "email" : {
                        "$exists" : true
                     }
                  }
               ]
            }
         },
         "info" : {
            "readOnly" : false,
            "uuid" : UUID("222e18ca-4a10-4a42-a8fe-c39255cc4c55")
         },
         "idIndex" : {
            "v" : 2,
            "key" : {
               "_id" : 1
            },
            "name" : "_id_",
            "ns" : "example.employees"
         }
      }
   ]
```

### Return Information for Read-Only Collections

You can specify a filter on any of the fields returned by
``db.getCollectionInfos()``.

For example, the following command returns information for all
collections in the ``example`` database where ``info.readOnly`` is
``true``:

```javascript
.. input::
   :language: javascript

   use example
   db.getCollectionInfos( { "info.readOnly" : true } )

.. output::
   :language: javascript

   [
      {
         "name" : "mylogs",
         "type" : "collection",
         "options" : {
            "capped" : true,
            "size" : 256
         },
         "info" : {
            "readOnly" : true,
            "uuid" : UUID("8e62116d-b6a0-490a-808c-258ccb7ea947")
         },
         "idIndex" : {
            "v" : 2,
            "key" : {
               "_id" : 1
            },
            "name" : "_id_",
            "ns" : "example.mylogs"
         }
      }
   ]
```
