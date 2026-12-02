=====================================

# Mongo.startSession() (mongosh method)

## Definition

.. method:: Mongo.startSession(<options>)

   Starts a `session` for the connection.
   `~bin.mongosh` assigns the session ID to commands associated
   with the session.

   .. |dbcommand| replace:: `startSession` command
   .. include:: /includes/fact-mongosh-shell-method-alt

   .. include:: /includes/client-sessions-reuse.rst

   The `~Mongo.startSession()` method can take a document with
   session options. The options available are:

   .. list-table::
      :header-rows: 1
      :widths: 20 80

      * - Field
        - Description

      * - causalConsistency

        - Boolean. Enables or disables :ref:`causal consistency
          <causal-consistency>` for the session.
          `Mongo.startSession()` enables ``causalConsistency``
          by default. Mutually exclusive with ``snapshot``.

          After starting a session, you cannot modify its
          ``causalConsistency`` setting.

          The session may have causal consistency enabled even
          though the `Mongo` connection object may have
          causal consistency disabled or vice versa. To set causal
          consistency on the connection object, see
          `Mongo.setCausalConsistency()`.

      * - readConcern

        - Document. Specifies the `read concern`.

          To modify the setting after starting a session, see
          :method:`Session.getOptions().setReadConcern()
          <Session.getOptions()>`.

      * - readPreference

        - Document. Specifies the `read preference`.

          The readPreference document contains the ``mode`` field and
          the optional ``tags`` field:

          .. code-block:: javascript

             { mode: <string>, tags: <array> }

          To modify the setting after starting a session, see
          :method:`Session.getOptions().setReadPreference()
          <Session.getOptions()>`.

      * - retryWrites

        - Boolean. Enables or disables the ability to retry writes upon
          encountering transient network errors.

          If you start `~bin.mongosh` with the
          :option:`--retryWrites <mongosh --retryWrites>` option, ``retryWrites`` is enabled by
          default for `Mongo.startSession()`.

          After starting a session, you cannot modify its
          ``retryWrites`` setting.

      * - snapshot 

        - Boolean. Enables `snapshot reads`
          for the session for MongoDB 5.0+ deployments. Mutually
          exclusive with ``causalConsistency``. 

      * - writeConcern

        - Document. Specifies the `write concern`.

          To modify the setting after starting a session, see
          :method:`Session.getOptions().setWriteConcern()
          <Session.getOptions()>`.

## Compatibility

.. |command| replace:: method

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

## Examples

The following starts a session with causal consistency and retryable
writes enabled on the `Mongo` connection object associated with
`~bin.mongosh`'s global ``db`` variable:

```javascript
db = db.getMongo().startSession({retryWrites: true, causalConsistency: true}).getDatabase(db.getName());
```
