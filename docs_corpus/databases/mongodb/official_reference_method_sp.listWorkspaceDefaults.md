===========================================

# sp.listWorkspaceDefaults() (mongosh method)

## Definition

.. method:: sp.listWorkspaceDefaults()

   Returns a document containing the default and maximum tier
   configuration for the current :atlas:`Stream Processing Workspace
   </atlas-sp/overview/#mongodb-expression-exp.Stream-Processing-Instance>`.
   This information describes the tier sizing capabilities of your workspace.

## Compatibility

This method is supported in `Atlas Stream Processing Workspaces`.

## Syntax

   
The `sp.listWorkspaceDefaults()` method has the following syntax:

```javascript
sp.listWorkspaceDefaults()
```

## Return Value

``sp.listWorkspaceDefaults()`` returns a document containing the following fields:

## Behavior

``sp.listWorkspaceDefaults()`` returns a single document describing
the default and maximum tier configuration for the current stream
processing workspace to ``STDOUT``.

## Access Control

Running ``sp.listWorkspaceDefaults()`` requires the :atlasrole:`atlasAdmin`
role.

## Example

The following example shows an expected response from
``sp.listWorkspaceDefaults()``:

```javascript
.. input:: 
   :language: sh

   sp.listWorkspaceDefaults()

.. output:: 
   :language: json
   :linenos:

   {
     defaultTierSize: "T2",
     maxTierSize: "T8"
   }
```

## Learn More

- :atlas:`Manage Stream Processors </atlas-sp/manage-stream-processor>`
- `sp.listStreamProcessors()`
- `sp.createStreamProcessor()`
