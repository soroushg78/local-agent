=========================

# rs.add() (mongosh method)

## Definition

.. method:: rs.add(host, arbiterOnly)

   Adds a member to a :term:`replica set`. To run the method, you must
   connect to the :term:`primary` of the replica set.

   .. list-table::
      :header-rows: 1
      :widths: 20 20 80
   
      * - Parameter
   
        - Type
   
        - Description
   
      * - ``host``
   
        - string or document
   
        - The new member to add to the replica set. Specify either as a string
          or a configuration document:
          
          - If a document, specify a replica set member configuration document
            as found in the :rsconf:`members` array. You must specify the
            :rsconf:`~members[n].host` field in the member configuration
            document.
          
            .. code-block:: javascript
          
               {
                 _id: <int>,
                 host: <string>,        // required
                 arbiterOnly: <boolean>,
                 buildIndexes: <boolean>,
                 hidden: <boolean>,
                 priority: <number>,
                 tags: <document>,
                 secondaryDelaySecs: <int>,
                 votes: <number>
              }
          
            For a description of the configuration field, refer to
            :rsconf:`members`.
          
          - If a string, specify the hostname and optionally the port number
            for the new member.
          
          
   
      * - ``arbiterOnly``
   
        - boolean
   
        - Optional. Applies only if the ``<host>`` value is a string. If ``true``, the
          added host is an arbiter.

   `rs.add()` provides a wrapper around some of the
   functionality of the `replSetReconfig` :term:`database
   command` and the corresponding `~bin.mongosh` helper
   `rs.reconfig()`. See the
   `/reference/replica-configuration` document for full
   documentation of all replica set configuration options.

## Compatibility

This method is available in deployments hosted in the following environments:

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

## IP Binding

> **Note:** 

   Before you bind your instance to a publicly-accessible IP address,
   you must secure your cluster from unauthorized access. For a complete
   list of security recommendations, see
   `security-checklist`. At minimum, consider
   `enabling authentication` and :ref:`hardening
   network infrastructure <network-config-hardening>`.

MongoDB binaries, `~bin.mongod` and `~bin.mongos`, bind
to localhost by default. If the :setting:`net.ipv6` configuration file
setting or the ``--ipv6`` command line option is set for the binary,
the binary additionally binds to the localhost IPv6 address.

By default `~bin.mongod` and `~bin.mongos` that are
bound to localhost only accept connections from clients that are
running on the same computer. This binding behavior includes
`~bin.mongosh` and other members of your replica set or sharded
cluster. Remote clients cannot connect to binaries that are bound only
to localhost.

To override the default binding and bind to other IP addresses, use the
:setting:`net.bindIp` configuration file setting or the ``--bind_ip``
command-line option to specify a list of hostnames or IP addresses.

> **Note:** 

   Starting in MongDB 5.0, `split horizon DNS 
   <https://en.wikipedia.org/wiki/Split-horizon_DNS>`__ nodes that are
   only configured with an IP address fail startup validation and
   report an error. See :parameter:`disableSplitHorizonIPCheck`.

For example, the following `~bin.mongod` instance binds to both
the localhost and the hostname ``My-Example-Associated-Hostname``, which is
associated with the IP address ``198.51.100.1``:

```none
mongod --bind_ip localhost,My-Example-Associated-Hostname
```

In order to connect to this instance, remote clients must specify
the hostname  or its associated IP address ``198.51.100.1``:

```none
mongosh --host My-Example-Associated-Hostname

mongosh --host 198.51.100.1
```

> **Note:** 

   To avoid configuration updates due to IP address changes, use DNS
   hostnames instead of IP addresses. It is particularly important to
   use a DNS hostname instead of an IP address when configuring replica
   set members or sharded cluster members.

   Use hostnames instead of IP addresses to configure clusters across a
   split network horizon. Starting in MongoDB 5.0, nodes that are only
   configured with an IP address fail startup validation and do not start.

## Behavior

`rs.add()` can, in some cases, trigger an election for primary
which will disconnect the shell (such as adding a new member with
a higher priority than the current primary). In such cases,
`~bin.mongosh` may display an error even if the operation
succeeds.

> **Note:** 

   .. include:: /includes/tip-repl-set-add-members.rst

## Example

.. _rs-add-member-new-replica-set:

### Add a Secondary to a New Replica Set

To add a new secondary member with default vote and priority settings
to a new replica set, you can call the `rs.add()` method with:

- Member Configuration Document

  .. code-block:: javascript

     rs.add( { host: "mongodbd4.example.net:27017" } )

- Host name

  .. code-block:: javascript

     rs.add( "mongodbd4.example.net:27017" )

.. _rs-add-member-configuration-document:

### Add a Secondary to an Existing Replica Set

Add a new secondary member with default vote and priority settings
to an existing replica set:

```javascript
rs.add( { host: "mongodbd4.example.net:27017" } )
```

> **Note:** 

   .. include:: /includes/tip-repl-set-add-members.rst

.. _rs-add-priority-0:

### Add a Priority 0 Member to a Replica Set

The following operation adds a `~bin.mongod` instance, running on
the host ``mongodb4.example.net`` and accessible on the default port
``27017``, as a `priority 0`
secondary member:

```javascript
rs.add( { host: "mongodbd4.example.net:27017", priority: 0 } )
```

You must specify the :rsconf:`members[n].host` field in the member
configuration document.

See the :rsconf:`members` for the available replica set member
configuration settings.

.. _rs-add-hostname:

### Add an Arbiter to a Replica Set

The following operation adds a `~bin.mongod` instance, running on
the host ``mongodb3.example.net`` and accessible on the default port
``27017`` as an arbiter:

- Member Configuration Document

  .. code-block:: javascript

     rs.add( { host: "mongodb3.example.net:27017", arbiterOnly: true } )

- Host name

  .. code-block:: javascript

     rs.add("mongodb3.example.net:27017", true)

See also:

- `/tutorial/expand-replica-set`
- `/tutorial/add-replica-set-arbiter`
- `/tutorial/replace-replica-set-member`
- `/tutorial/remove-replica-set-member`
