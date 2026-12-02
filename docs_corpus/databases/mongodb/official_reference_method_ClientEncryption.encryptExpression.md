# ClientEncryption.encryptExpression() (mongosh method)

.. method:: ClientEncryption.encryptExpression(keyId, expression, encOptions)

   ``ClientEncryption.encryptExpression`` encrypts an :ref:`MQL expression
   <mql-reference>` to query a range index, using the queried field's ``keyId``
   and the query type and algorithm from the ``encOptions`` document. It
   returns the encrypted result of the query.

   :returns:
  
   The encrypted result of the query as a :bsontype:`binary data
   <Binary>`  object with `subtype 6 <https://github.com/mongodb/specifications/blob/master/source/client-side-encryption/subtype6.rst>`_.

## Compatibility

This command is available in deployments hosted in the following
environments: 

- `{+atlas+} 
  <https://www.mongodb.com/docs/atlas>`__: The fully
  managed service for MongoDB deployments in the cloud

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## Syntax

```javascript
clientEncryption = db.getMongo().getClientEncryption()
  
clientEncryption.encryptExpression(
   keyId,
   expression,
   encOptions
)
```

## Behavior

The `~bin.mongosh` client-side field level and queryable 
encryption methods require a database connection configured for 
client-side encryption. If the current database connection was not 
initiated with client-side field level encryption enabled, either:

- Use the `Mongo()` constructor from the ``mongosh``
  to establish a connection with the required client-side field
  level encryption options. The ``Mongo()`` method supports the
  following Key Management Service (KMS) providers for Customer
  Master Key (CMK) management:

  - `Amazon Web Services KMS`
  - `Azure Key Vault`
  - `Google Cloud Platform KMS`
  - `Locally Managed Key`

*or*

- Use the ``mongosh`` :ref:`command line options
  <mongosh-client-side-field-level-encryption-options>` to establish a
  connection with the required options. The command line options only
  support the :ref:`Amazon Web Services KMS
  <qe-fundamentals-kms-providers-aws>` provider for CMK management. 

## Examples

```javascript
clientEncryption.encryptExpression(
   UUID("64e2d87d-f168-493c-bbdf-a394535a2cb9"),
   {
      $and: [{ val: { $gt: Int32('100') } }, { val: { $lt: Int32('150') } }]
   },
   {
      algorithm: 'range',
      queryType: 'range',
      rangeOptions: { min: Int32('0'), max: Int32('200') },
      contentionFactor: 8
   })
```

If successful, ``ClientEncryption.encryptExpression`` returns the encrypted 
query result.

## Learn More

For complete documentation on initiating MongoDB connections with
{+csfle+} or {+qe+} enabled, see `Mongo()`.
