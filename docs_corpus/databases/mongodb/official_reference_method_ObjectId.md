.. _server-objectid:

# ObjectId() (mongosh method)

.. _core-object-id-class:

## Description

.. method:: ObjectId(<value>)

   .. include:: /includes/fact-mongosh-shell-method

   Returns a new `objectid`. The 12-byte `objectid` consists
   of:

   .. include:: /includes/fact-ObjectId-construct.rst

## Compatibility

.. |operator-method| replace:: ``ObjectId()``

You can use |operator-method| for deployments hosted in the following
environments:

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

`ObjectId()` can accept one of the following inputs:

## Methods

`ObjectId()` has the following methods:

## Behavior

Starting in MongoDB 5.0, `mongosh` replaces the legacy ``mongo``
shell. The ``ObjectId()`` methods work differently in ``mongosh`` than
in the legacy ``mongo`` shell. For more information on the legacy
methods, see `Legacy mongo Shell`.

## Examples

### Generate a New ObjectId

To generate a new ObjectId, use `ObjectId()` with no argument:

```javascript
newObjectId = ObjectId()
```

In this example, the value of ``newObjectId`` is:

```javascript
ObjectId("507f1f77bcf86cd799439011")
```

### Return a Hexadecimal String

To return the ObjectId as a hexadecimal string, use the ``toString()``
method.

```javascript
ObjectId("507f191e810c19729de860ea").toString()
```

The method returns:

```none
507f191e810c19729de860ea
```

### Specify a Date

You can use a custom `document-bson-type-date` to specify an ObjectId. 

.. procedure::
   :style: normal

   .. step:: Set a variable for your specified date

      Internally, Date objects are stored as signed 
      64-bit integer that represents the number of milliseconds since the 
      :wikipedia:`Unix epoch`. To learn more, see `Date()`.

      .. code-block:: javascript
         :copyable: true
         
         myDate = new Date( "2024-01-01" )

   .. step:: Convert your Date object to seconds
      
      .. code-block:: javascript
         :copyable: true
         
         timestamp = Math.floor( myDate / 1000 )

   .. step:: Set your new ObjectId with ``timestamp`` as the argument 

      You can verify the Date by using `ObjectId.getTimestamp()`.

      .. io-code-block::
         :copyable: true
         
         .. input::
            :language: javascript

            newObjectId = ObjectId(timestamp) 
            
         .. output::
            :language: javascript

            ObjectId("6592008029c8c3e4dc76256c")

### Specify an Integer String

If you want to adjust the ObjectId timestamp, use an integer to generate
a new ObjectId.

```javascript
newObjectId = ObjectId(32)
```

The ObjectId value resembles:

```javascript
ObjectId("00000020f51bb4362eee2a4d")
```

The example ObjectId consists of:

- A four byte time stamp, ``00000020``
- A five byte random element, ``f51bb4362e``
- A three byte counter, ``ee2a4d``

The first four bytes of the ObjectId are the number of seconds since the
:wikipedia:`Unix epoch`. In this example, the ObjectId timestamp is
``00000020`` which is ``32`` in hexadecimal.

### Specify a Hexadecimal String

If you want to use a hexadecimal string to specify an ObjectId, pass a
unique, 24 character hexadecimal value when you call
`ObjectId()`:

```javascript
newObjectId = ObjectId("507f191e810c19729de860ea")
```

.. seealso::

   `ObjectId BSON Type`
