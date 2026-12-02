.. _databases-and-collections:

# Databases and Collections in MongoDB

.. dismissible-skills-card::
   :skill: MongoDB Architecture Essentials
   :url: https://learn.mongodb.com/skills?openTab=architecture

MongoDB stores data records as :term:`documents <document>`
(`BSON documents`) in
:term:`collections <collection>`. A :term:`database <database>`
holds one or more collections.

You can manage :atlas:`databases </atlas-ui/databases>` and
:atlas:`collections </atlas-ui/collections>` using the Atlas UI,
`~bin.mongosh`, or |compass|. This page covers Atlas UI
procedures. For self-managed deployments, use
`~bin.mongosh` or |compass|.

Select your client:

## Databases

### Create a Database

.. _collections:

## Collections

MongoDB stores documents in collections. Collections are
analogous to tables in relational databases.

### Create a Collection

If a collection does not exist, MongoDB creates the collection
when you first store data for that collection.

### Schema Validation

By default, documents in a collection do not share a schema.
Fields and data types can vary across documents.

You can enforce :ref:`schema validation rules
<schema-validation-overview>` during insert and update
operations.

For {+atlas+} deployments, the :ref:`Performance Advisor
<performance-advisor>` and the {+atlas+} UI detect common
schema design issues and suggest modifications that follow
MongoDB best practices. To learn more, see
:atlas:`Schema Suggestions
</performance-advisor/schema-suggestions/#schema-suggestions>`.

### Modifying Document Structure

To add, remove, or retype fields in a collection's documents,
update the existing documents.

.. _collections-uuids:

### Unique Identifiers

Collections are assigned an immutable
:abbr:`UUID (Universally unique identifier)` that remains
consistent across all replica set members and shards.

.. toctree::
   :titlesonly:
   :hidden:

   Views </core/views>
   On-Demand Materialized Views </core/materialized-views>
   Capped Collections </core/capped-collections>
   Clustered Collections </core/clustered-collections>
