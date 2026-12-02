====================================

# sp.processor.stop() (mongosh method)

## Definition

.. method:: sp.processor.stop()

.. versionadded:: 7.0

   Stops a named
   :atlas:`Stream Processor
   </atlas-sp/overview/#mongodb-expression-exp.Stream-Processor>` on
   the current :atlas:`Stream Processing Workspace
   </atlas-sp/overview/#mongodb-expression-exp.Stream-Processing-Instance>`.

## Compatibility

This method is supported in `Atlas Stream Processing Workspaces`.

## Syntax

   
The `sp.processor.stop()` method has the following syntax:

```json
sp.processor.stop(
  {
    <options>
  }
)
```

## Command Fields

``sp.processor.stop()`` takes a generic, optional ``<options>`` document 
whose fields are passed to the underlying stop command.

## Behavior

``sp.processor.stop()`` stops a named stream processor on the
current stream processing workspace. The stream processor must be in a
``running`` state. If you invoke ``sp.processor.stop()`` for a
stream processor that is not ``running``, ``mongosh`` will return an error. 

## Access Control

The user running ``sp.processor.stop()`` must have the
:atlasrole:`atlasAdmin` role.

## Example

The following example stops a stream processor named ``solarDemo``.

```javascript
sp.solarDemo.stop()
```

## Learn More

- :atlas:`Manage Stream Processors </atlas-sp/manage-stream-processor>`
