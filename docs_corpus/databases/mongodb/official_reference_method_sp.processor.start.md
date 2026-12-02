=====================================

# sp.processor.start() (mongosh method)

## Definition

.. method:: sp.processor.start()

.. versionadded:: 7.0

   Starts a named
   :atlas:`Stream Processor
   </atlas-sp/overview/#mongodb-expression-exp.Stream-Processor>` on
   the current :atlas:`Stream Processing Workspace
   </atlas-sp/overview/#mongodb-expression-exp.Stream-Processing-Instance>`.

## Compatibility

This method is supported in `Atlas Stream Processing Workspaces`.

## Syntax

   
The `sp.processor.start()` method has the following syntax:

```json
sp.processor.start(
  {
    <options>
  }
)
```

## Command Fields

``sp.processor.start()`` takes a generic, optional ``<options>`` document 
whose fields are passed to the underlying start command. These fields can be:

## Behavior

``sp.processor.start()`` starts a named stream processor on the
current stream processing workspace. The stream processor must be in a
``STOPPED`` state. If you invoke ``sp.processor.start()`` for a
stream processor that is not ``STOPPED``, ``mongosh`` will return an error.

## Access Control

The user running ``sp.processor.start()`` must have the
:atlasrole:`atlasAdmin` role.

## Example

The following example starts a stream processor named ``solarDemo``.

```sh
sp.solarDemo.start()
```

## Learn More

- :atlas:`Manage Stream Processors </atlas-sp/manage-stream-processor>`
