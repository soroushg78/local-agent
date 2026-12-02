.. _read-preference:
.. _replica-set-read-preference:
.. _replica-set-read-preference-background:

# Read Preference

Read preference describes how MongoDB clients route read operations to
the members of a :term:`replica set`.

By default, an application directs its read operations to the
:term:`primary` member in a :term:`replica set` (that is, read 
preference mode "primary"). But, clients can specify a read preference 
to send read operations to secondaries.

Read preference consists of the :ref:`read preference mode
<read-pref-modes-summary>` and optionally, a :ref:`tag set list
<replica-set-read-preference-tag-sets>`, and the
`maxStalenessSeconds`
option.

.. _read-pref-summary:
.. _read-pref-modes-summary:

## Read Preference Modes

The following table summarizes the read preference modes.

- For all modes, a member is *available* when it responds to the client's
  periodic monitoring checks, which confirm that the member is reachable over
  the network and able to respond to requests.

- For all modes except ``primary``, a member is *eligible* if it satisfies the
  read preference's `maxStalenessSeconds`
  option and any specified `tag set lists`. 

- For all modes except ``primary``, the :urioption:`localThresholdMS` 
  connection string option sets the local threshold that the client uses to 
  calculate the `latency window` 
  when choosing among eligible members.

> **Note:** 

   Read preference modes provide no guarantee that an operation succeeds.
   Availability and eligibility determine which members the client
   considers, but a selected member can still reject an operation, such as when
   it is under load.

For detailed description of the read preference modes, see
`replica-set-read-preference-modes`.

## Behavior

- All read preference modes except :readmode:`primary` may return
  stale data because :term:`secondaries <secondary>` replicate
  operations from the primary in an asynchronous process.
  [#edge-cases-2-primaries]_ Ensure that your application can
  tolerate stale data if you choose to use a non-:readmode:`primary`
  mode.

- Read preference does not affect the visibility of data.
  Clients can see the results of writes before they are
  acknowledged or have propagated to a majority of replica set
  members. For details, see
  `/core/read-isolation-consistency-recency`.

- Read preference does not affect
  `causal consistency`. The
  `causal consistency guarantees` provided by
  causally consistent sessions for read operations with
  :readconcern:`"majority"` read concern and write	operations with
  :writeconcern:`"majority"` write concern hold across all members
  of the MongoDB deployment.	

> **Note:** 
   
   Starting in MongoDB version 8.2, long-running secondary reads in a 
   sharded cluster may automatically terminate before orphaned document 
   deletion following a chunk migration.

   The :parameter:`terminateSecondaryReadsOnOrphanCleanup` parameter 
   controls this behavior. To learn more about handling long-running
   secondary reads, see `long-running-secondary-reads`.

.. _replica-set-read-preference-modes:

## Read Preference Modes

.. readmode:: primary

   All read operations use only the current replica set
   :term:`primary`. [#edge-cases-2-primaries]_ This is the default read
   mode. If the primary is unavailable, read operations produce an
   error or throw an exception.

   The :readmode:`primary` read preference mode is not compatible with
   read preference modes that use :ref:`tag set lists
   <replica-set-read-preference-tag-sets>` or :ref:`maxStalenessSeconds 
   <replica-set-read-preference-max-staleness>`. 
   If you specify tag set lists or a ``maxStalenessSeconds`` value
   with :readmode:`primary`, the driver will produce an error.

   .. include:: /includes/extracts/transactions-read-pref.rst

.. readmode:: primaryPreferred

   Operations read from the primary member of the set if it is
   available. If the primary is unavailable, such as during :term:`failover`
   situations, operations read from secondary members that satisfy the
   read preference's ``maxStalenessSeconds`` and tag set lists.

   .. include:: /includes/extracts/maxStaleness-primaryPreferred.rst

   .. include:: /includes/extracts/tagSets-primaryPreferred.rst

   .. include:: /includes/extracts/maxStaleness-and-tagSets-general.rst

   .. include:: /includes/extracts/secondary-reads-stale-data-primaryPreferred.rst

   .. include:: /includes/primaryPreferred-systemOverloaded.rst

.. readmode:: secondary

   Operations read *only* from the :term:`secondary` members of the set.
   If no secondaries are available, then this read operation produces an
   error or exception.

   Most replica sets have at least one secondary, but there are
   situations where there may be no available secondary. For example, a
   replica set with a primary, a secondary, and an
   :term:`arbiter` may not have any secondaries if a member is in
   recovering state or unavailable.

   .. include:: /includes/extracts/maxStaleness-secondary.rst
   
   .. include:: /includes/extracts/tagSets-secondary.rst
   
   .. include:: /includes/extracts/maxStaleness-and-tagSets-general.rst
   
   .. include:: /includes/extracts/secondary-reads-stale-data-secondary.rst

.. readmode:: secondaryPreferred

   .. include:: /includes/secondaryPreferred-read-mode.rst

   .. include:: /includes/extracts/maxStaleness-secondaryPreferred.rst

   .. include:: /includes/extracts/tagSets-secondaryPreferred.rst

   .. include:: /includes/extracts/maxStaleness-and-tagSets-general.rst

   .. include:: /includes/extracts/secondary-reads-stale-data-secondaryPreferred.rst

.. readmode:: nearest

   The driver reads from a member whose network latency falls within
   the acceptable latency window. Reads in the :readmode:`nearest` mode
   do not consider whether a member is a primary or
   secondary when routing read operations: primaries and
   secondaries are treated equivalently.

   Set this mode to minimize the effect of network latency
   on read operations without preference for current or stale data.
    
   When the read preference includes a :ref:`maxStalenessSeconds value
   <replica-set-read-preference-max-staleness>`, the client estimates
   how stale each secondary is by comparing the secondary's last write
   to that of the primary, if available, or to the secondary with the
   most recent write if there is no primary. The client will then
   filter out any secondary whose estimated lag is greater than
   ``maxStalenessSeconds`` and randomly direct the read to a remaining
   member (primary or secondary) whose network latency falls within the
   :ref:`acceptable latency window
   <replica-set-read-preference-behavior-nearest>`.

   If you specify a :ref:`tag set list
   <replica-set-read-preference-tag-sets>`, the client attempts to
   find a replica set member that matches the specified tag set lists and
   directs reads to an arbitrary member from among the :ref:`nearest
   group <replica-set-read-preference-behavior-nearest>`.

   .. include:: /includes/extracts/maxStaleness-and-tagSets-nearest.rst

   .. include:: /includes/extracts/secondary-reads-stale-data-nearest.rst

.. seealso::

   To learn about use cases for specific read preference settings,
   see `read-preference-use-cases`. 

.. _read-preference-configure:

## Configure Read Preference

When using a MongoDB driver, you can specify the read preference using
the driver's read preference API. See the driver :driver:`API
documentation </>`. You can also set the read preference when
:ref:`connecting to the replica set or sharded cluster
<connections-read-preference>`. For an example, see :ref:`connection
string <connections-read-preference>`.

For a given read preference, the MongoDB drivers use the same
:ref:`member selection logic
<replica-set-read-preference-behavior-member-selection>`.

When using `~bin.mongosh`, see
`cursor.readPref()` and `Mongo.setReadPref()`. 

## Read Preference and Transactions

## Additional Considerations

Consider the following points when using `$merge` or
`$out` stages in an :ref:`aggregation pipeline
<aggregation-pipeline>`:

- Starting in MongoDB 5.0, pipelines with a ``$merge`` stage can run on
  replica set :term:`secondary` nodes if all the nodes in the cluster
  have the `featureCompatibilityVersion` set to ``5.0``
  or higher and the `read preference`
  allows secondary reads.

  - ``$merge`` and ``$out`` stages run on secondary nodes, but write
    operations are sent to the :term:`primary` node.

  - Not all driver versions support ``$merge`` operations sent to
    the secondary nodes. For details, see the :driver:`driver </>`
    documentation.

- In earlier MongoDB versions, pipelines with ``$out`` or ``$merge``
  stages always run on the primary node and read preference isn't
  considered.

For `mapReduce` operations, only "inline"
`mapReduce` operations that do not write data support read
preference. Otherwise, `mapReduce` operations run on the
primary member.

.. [#edge-cases-2-primaries]

   .. include:: /includes/footnote-two-primaries-edge-cases.rst

.. toctree::
   :titlesonly:
   :hidden:
   
   Use Cases </core/read-preference-use-cases>
   Tag Sets </core/read-preference-tags>
   Configure Tag Sets </tutorial/configure-replica-set-tag-sets>
   maxStalenessSeconds </core/read-preference-staleness>
