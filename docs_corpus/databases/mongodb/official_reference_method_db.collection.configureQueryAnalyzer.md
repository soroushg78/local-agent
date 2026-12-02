.. _configureQueryAnalyzer-method:

# db.collection.configureQueryAnalyzer() (mongosh method)

## Definition

.. method:: db.collection.configureQueryAnalyzer(options)

   Configures query sampling for a collection on a replica set or
   sharded cluster. Sampled queries provide information to 
   `analyzeShardKey` to calculate metrics about read and 
   write distribution of a shard key.
   
   The `db.collection.configureQueryAnalyzer()` method wraps the
   `configureQueryAnalyzer` command.

   :returns: 
      A document containing fields describing the old configuration, if
      one exists, and fields describing the new configuration. For
      details, see :ref:`<cqa-output>`.

## Compatibility

.. |command| replace:: method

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

## Syntax

The method has the following syntax:

```javascript
db.collection.configureQueryAnalyzer( 
   {
     mode: <string>,
     samplesPerSecond: <double>
   } 
)
```

### Fields

.. |CQA| replace:: ``db.collection.configureQueryAnalyzer()``

|CQA| has the following fields:

## Access Control

For details, see :ref:`configureQueryAnalyzer Access Control 
<cqa-access-control>`.

## Behavior

For behavior, see :ref:`configureQueryAnalyzer Behavior 
<cqa-behavior>`.

## Output

For details, see `configureQueryAnalyzer Output`.

## Examples

For examples, see :ref:`configureQueryAnalyzer Examples 
<cqa-examples>`.

## Learn More

- `analyzeShardKey`
- `configureQueryAnalyzer`
- `$listSampledQueries`
