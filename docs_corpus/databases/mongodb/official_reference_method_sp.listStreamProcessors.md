==========================================

# sp.listStreamProcessors() (mongosh method)

## Definition

.. method:: sp.listStreamProcessors()

.. versionadded:: 7.0

   Returns documents for each named
   :atlas:`Stream Processor
   </atlas-sp/overview/#mongodb-expression-exp.Stream-Processor>` on
   the current :atlas:`Stream Processing Workspace
   </atlas-sp/overview/#mongodb-expression-exp.Stream-Processing-Instance>`. Each
   document provides descriptive information including the name,
   current state, and pipeline of a stream processor.

## Compatibility

This method is supported in `Atlas Stream Processing Workspaces`.

## Syntax

   
The `sp.listStreamProcessors()` method has the following syntax:

```json
sp.listStreamProcessors(
  {
   <filter>
  }
)
```

## Command Fields

``sp.listStreamProcessors()`` takes these fields:

## Behavior

``sp.listStreamProcessors()`` returns documents describing all of
the named stream processors on the current stream processing workspace
to ``STDOUT``. 

## Access Control

The user running ``sp.listStreamProcessors()`` must have the
:atlasrole:`atlasAdmin` role.

## Example

The following example shows an expected response from
``sp.listStreamProcessors()`` when the command is called without any
filter:

```javascript
.. input:: 
   :language: sh

   sp.listStreamProcessors()

.. output:: 
   :language: json
   :linenos:

   {
```

	id: '0135',
	name: "proc01",
	last_modified: ISODate("2023-03-20T20:15:54.601Z"),
	state: "RUNNING",
	error_msg: '',
	pipeline: [
	  {
	    $source: {
	      connectionName: "myKafka", 
	      topic: "stuff"
	    }
	  },
	  {
	    $match: { 
	      temperature: 46 
	    }
	  },
	  {
	    $emit: {
	      connectionName: "mySink",
	      topic: "output",
	    }  
	  }
	],
	lastStateChange: ISODate("2023-03-20T20:15:59.442Z")
      },
      {   
	id: '0218',
	name: "proc02",
	last_modified: ISODate("2023-03-21T20:17:33.601Z"),
	state: "STOPPED",
	error_msg: '',
	pipeline: [
	  {
	    $source: {
	      connectionName: "myKafka", 
	      topic: "things"
	    }
	  },
	  {
	    $match: { 
	      temperature: 41 
	    }
	  },
	  {
	    $emit: {
	      connectionName: "mySink",
	      topic: "results",
	    }  
	  }
	],
	lastStateChange: ISODate("2023-03-21T20:18:26.139Z")
      }

The following example shows an expected response if you invoke
``sp.listStreamProcessors()`` filtering for only those stream
processors with a ``state`` of ``running``.

```javascript
.. input:: 
   :language: sh

   sp.listStreamProcessors({"state": "running"})

.. output:: 
   :language: json
   :linenos:

   {
```

	id: '0135',
	name: "proc01",
	last_modified: ISODate("2023-03-20T20:15:54.601Z"),
	state: "RUNNING",
	error_msg: '',
	pipeline: [
	  {
	    $source: {
	      connectionName: "myKafka", 
	      topic: "stuff"
	    }
	  },
	  {
	    $match: { 
	      temperature: 46 
	    }
	  },
	  {
	    $emit: {
	      connectionName: "mySink",
	      topic: "output",
	    }  
	  }
	],
	lastStateChange: ISODate("2023-03-20T20:15:59.442Z")
      }

## Learn More

- :atlas:`Manage Stream Processors </atlas-sp/manage-stream-processor>`
