======================================

# sp.processor.modify() (mongosh method)

## Definition

.. method:: sp.processor.modify()

Modifies a named :atlas:`Stream Processor
</atlas-sp/overview/#mongodb-expression-exp.Stream-Processor>` on the
current :atlas:`Stream Processing Workspace
</atlas-sp/overview/#mongodb-expression-exp.Stream-Processing-Instance>`.

## Compatibility

This method is supported in `Atlas Stream Processing Workspaces`.

## Syntax

The `sp.processor.modify()` method has the following syntax: 

```javascript
sp.processor.modify({
  pipeline: [
    <pipeline>
  ],
  name: <name>,
  dlq: {
    connectionName: <connectionName>,
    db: <db>,
    coll: <coll>
  },
  resumeFromCheckpoint: <resumeFromCheckpoint>,
  tier: <tier>
})
```

## Command Fields

``sp.processor.modify()`` takes the following fields:

## Behavior

The stream processor must be in a ``STOPPED`` state before you invoke
this method. The ``pipeline`` argument replaces the processor's entire
existing pipeline, including stages that you do not change.

By default, the modified processor resumes from its last checkpoint. If
you set ``resumeFromCheckpoint`` to ``false``, the modified
processor retains only summary statistics. When you modify a processor
with open windows, {+atlas-sp+} recomputes those windows on the updated
pipeline.

For limitations that apply when you modify stream processors, see
:atlas:`Modify a Stream Processor
</atlas-sp/manage-stream-processor/#limitations>`.

## Access Control

To run ``sp.processor.modify()``, you must have the
:atlasrole:`atlasAdmin` role.

## Example

The example changes a stopped stream processor named ``solarDemo``
to add a ``$match`` stage, rename it, update its tier, and configure
a dead letter queue:

```javascript
.. input::
   :language: javascript

   sp.solarDemo.modify({
     pipeline: [
       { $source: { connectionName: "sample_stream_solar" }},
       { $match: { device_id: "device_0" }},
       { $merge: { into: {
           connectionName: "cluster0",
           db: "testout",
           coll: "testout2"
       }}}
     ],
     name: "solarDemoRenamed",
     dlq: {
       connectionName: "cluster0",
       db: "testout",
       coll: "dlq"
     },
     resumeFromCheckpoint: true,
     tier: "SP10"
   })

.. output::
   :language: javascript

   { ok: 1 }
```

Start the renamed processor, then run ``sp.listStreamProcessors()``
to verify the name, tier, and dead letter queue changes:

```javascript
.. input::
   :language: javascript

   sp.solarDemoRenamed.start()
   sp.listStreamProcessors()

.. output::
   :language: javascript

   [
     {
       id: '6a39b08e6d9040e1cef8e31f',
       name: 'solarDemoRenamed',
       lastModified: ISODate('2026-06-22T22:00:46.858Z'),
       state: 'STARTED',
       tier: 'SP10',
       errorMsg: '',
       workers: [ 'worker-5f4c5bbc9d-7hg2q' ],
       pipeline: [
         { '$source': { connectionName: 'sample_stream_solar' } },
         { '$match': { device_id: 'device_0' } },
         {
           '$merge': {
             into: {
               connectionName: 'cluster0',
               db: 'testout',
               coll: 'testout2'
             }
           }
         }
       ],
       lastStateChange: ISODate('2026-06-22T22:01:16.835Z'),
       dlq: {
         connectionName: 'cluster0',
         db: 'testout',
         coll: 'dlq'
       }
     }
   ]
```

Run `sp.processor.sample()` to verify the pipeline
change:

```javascript
.. input::
   :language: javascript

   sp.solarDemoRenamed.sample()

.. output::
   :language: javascript

   {
     device_id: 'device_0',
     group_id: 9,
     timestamp: '2026-06-22T22:01:25.828+00:00',
     max_watts: 450,
     event_type: 0,
     obs: {
       watts: 122,
       temp: 18
     }
   }
   {
     device_id: 'device_0',
     group_id: 3,
     timestamp: '2026-06-22T22:01:26.828+00:00',
     max_watts: 450,
     event_type: 0,
     obs: {
       watts: 377,
       temp: 7
     }
   }
```

## Learn More

- :atlas:`Manage Stream Processors </atlas-sp/manage-stream-processor>`
