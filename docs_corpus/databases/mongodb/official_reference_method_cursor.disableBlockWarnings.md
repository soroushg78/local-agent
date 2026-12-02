==============================================

# cursor.disableBlockWarnings() (mongosh method)

## Definition

.. method:: cursor.disableBlockWarnings()

   .. include:: /includes/fact-mongosh-shell-method.rst

   Use the ``disableBlockWarnings()`` cursor option to silence warnings
   that ``mongosh`` prints when you run blocking calls on cursors, such
   as ``.next()`` or ``.hasNext()`` on change streams and tailable
   cursors.

## Syntax

```javascript
db.<collection>.find(<match document>).disableBlockWarnings()
```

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

## Example

The following example silences warnings on a tailable cursor that is
stored in a variable called ``myTailableCursor``:

```javascript
myTailableCursor.disableBlockWarnings()
```
