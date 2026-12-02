============================

# rs.freeze() (mongosh method)

## Description

.. method:: rs.freeze(seconds)

   Makes the current :term:`replica set` member ineligible to become
   :term:`primary` for the period specified.

   .. |dbcommand| replace:: `replSetFreeze` command
   .. include:: /includes/fact-mongosh-shell-method-alt

   The `rs.freeze()` method has the following parameter:

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``seconds``
   
        - number
   
        - The duration the member is ineligible to become primary.
          

## Compatibility

This method is available in deployments hosted in the following environments:

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB
