.. _aggregation-pipeline:

# Aggregation Pipeline

.. dismissible-skills-card::
   :skill: Fundamentals of Data Transformation
   :url: https://learn.mongodb.com/skills?openTab=aggregation

An aggregation pipeline consists of one or more :ref:`stages
<aggregation-pipeline-operator-reference>` that process documents. These 
documents can come from a collection, a view, or a specially designed stage. 

Each stage performs an operation on the input documents. For example, a stage 
can `$filter` documents, `$group` documents, and calculate 
values. The documents that a stage outputs are then passed to the next stage in 
the pipeline.

An aggregation pipeline can return results for groups of documents. You can also 
update documents with an aggregation pipeline using the stages shown in 
`updates-agg-pipeline`.

> **Note:** 

   Aggregation pipelines run with the
   `db.collection.aggregate()` method do not modify documents in
   a collection, unless the pipeline contains a `$merge` or
   `$out` stage.

.. |page-topic| replace:: :atlas:`run aggregation pipelines in the UI </atlas-ui/agg-pipeline>`

When you run aggregation pipelines on {+atlas+} deployments in the
{+atlas+} UI, you can preview the results at each stage.

You can also use an :abbr:`LLM (large language model)` to generate aggregation
pipelines from natural language. To learn more, see
`natural-language-to-mongodb`.

.. _aggregation-pipeline-examples:

## Complete Aggregation Pipeline Examples

The `aggregation-complete-examples` section contains step-by-step
tutorials for common aggregation tasks, with examples for MongoDB Shell
and each of the :driver:`official MongoDB drivers </>`.

## Run an Aggregation Pipeline

To run an aggregation pipeline, use:

- `db.collection.aggregate()` or

- `aggregate`

.. _aggregation-pipeline-stages-details:

## Additional Aggregation Pipeline Stage Details

An aggregation pipeline consists of one or more :ref:`stages
<aggregation-pipeline-operator-reference>` that process documents:

- A stage does not need to output one document for every input
  document. Some stages produce new documents or filter documents out.
- The same stage can appear multiple times in a pipeline, except for
  `$out`, `$merge`, and `$geoNear`.

For all aggregation stages, see
`aggregation-pipeline-operator-reference`.

.. _aggregation-pipeline-expressions:

### Expressions and Operators

In aggregation pipelines, expressions define how the stage processes  
each input document in the pipeline. For example, expressions can define 
which documents to include, how to reshape fields, or how to compute new values.

Some aggregation pipeline stages accept :term:`expressions
<expression>`. Operators calculate values based on input expressions.

In the MongoDB Query Language, you can build expressions from the
following components:

For example, ``{ $add: [ 3, "$inventory.total" ] }`` is an expression
that consists of the ``$add`` operator and two operands:

- The constant ``3``
- The `field path expression`
  ``"$inventory.total"``

The expression returns the result of adding 3 to the value at path
``inventory.total`` of the input document.

.. _agg-quick-ref-field-paths:

> **Note:** Accessing Array Element Indexes in $map, $filter, and $reduce
   
   .. include:: /includes/array-element-index.rst

### Field Paths

:term:`Field path <field path>` expressions access fields in input
documents. Prefix the field name with a dollar sign ``$``. For example,
``"$user"`` references the ``user`` field, and ``"$user.name"``
references the embedded ``user.name`` field.

For more examples, see `agg-field-paths`.

.. _aggregation-update-documents:

## Update Documents Using an Aggregation Pipeline

To update documents with an aggregation pipeline, use:

  

## Other Considerations

### Aggregation Pipeline Limitations

For limits on value types and result size, see
`agg-pipeline-limits`.

### Aggregation Pipelines and Sharded Collections

Aggregation pipelines support operations on sharded collections. See
`aggregation-pipeline-sharded-collection`.

> **Note:** Aggregation Pipelines as an Alternative to Map-Reduce
   
   Starting in MongoDB 5.0, `map-reduce` is deprecated. 
   
   For examples of aggregation pipeline alternatives to map-reduce, see:

   - `map-reduce-to-agg-pipeline`

   - `map-reduce-examples`

## Learn More

To learn more about aggregation pipelines, see:

- `aggregation-expression-operators`

- `aggregation-pipeline-operator-reference`

.. toctree::
   :titlesonly:
   :hidden:

   Expressions, Accumulators, and Window Functions </core/expressions-accumulators-and-window-functions>
   Field Paths </core/field-paths>
   Optimization </core/aggregation-pipeline-optimization>
   Limits </core/aggregation-pipeline-limits>
   Sharded Collections </core/aggregation-pipeline-sharded-collections>
   Complete Pipeline Examples </tutorial/aggregation-complete-examples>
