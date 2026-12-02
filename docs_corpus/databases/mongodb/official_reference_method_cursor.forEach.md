=================================

# cursor.forEach() (mongosh method)

## Definition

.. method:: cursor.forEach(function)

   .. include:: /includes/fact-mongosh-shell-method.rst

   Iterates the cursor to apply a JavaScript ``function`` to each
   document from the cursor.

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

## Syntax

The method has the following syntax:

```javascript
db.collection.find().forEach( <function> )
```

## Method Fields

The method accepts the following field:

## Examples

Create the ``users`` collection:

```none
db.users.insertMany( [
   { name: "John" },
   { name: "Jane" }
] )
```

The following example uses ``forEach()`` with the
`~db.collection.find()` method to print the user names that are
read from the ``users`` collection. ``myDoc`` stores the current
document.

```none
db.users.find().forEach( function( myDoc ) {
   print( "User name: " + myDoc.name )
} )
```

Example output:

```none
User name: John
User name: Jane
```

Starting in `~bin.mongosh` 2.1.0, you can also use ``for-of``
loops. The following example returns the same results as the previous
example:

```none
for ( const myDoc of db.users.find() ) {
   print( "User name: " + myDoc.name )
}
```

## Learn More

For a method that has similar functionality, see `cursor.map()`.
