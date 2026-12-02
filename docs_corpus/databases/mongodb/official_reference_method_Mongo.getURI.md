===============================

# Mongo.getURI() (mongosh method)

## Definition

.. method:: Mongo.getURI()

   :returns: The connection string for the current active connection.

   See the `mongodb-uri` for more information.

## Syntax

The command takes the following form:

```javascript
db.getMongo().getURI()
```

You can use this method to return a URI string for a connection, which
you can then use to create a new ``Mongo()`` instance:

```javascript
new Mongo(db.getMongo().getURI())
```

## Example

To return the current connection string, enter the following:

```javascript
.. input:: 
   :language: js 
   
   db.getMongo().getURI()

.. output:: 
   :language: js 
   
   mongodb://127.0.0.1:27019/?directConnection=true&serverSelectionTimeoutMS=2000&appName=mongosh+2.1.4
```
