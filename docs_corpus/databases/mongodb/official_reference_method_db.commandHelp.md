=================================

# db.commandHelp() (mongosh method)

## Description

.. method:: db.commandHelp(command)

   Displays help text for the specified :term:`database command`. See
   the `/reference/command`.

   The `db.commandHelp()` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``command``
   
        - string
   
        - The name of a :term:`database command`.
          
          

## Compatibility

This method is available in deployments hosted in the following environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

> **Note:** 

   This command has limited support in all {+atlas+} clusters.
   For more information, see :atlas:`Unsupported Commands </unsupported-commands>`.

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
