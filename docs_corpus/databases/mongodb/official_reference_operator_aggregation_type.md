============================

# $type  (expression operator)

## Definition

.. expression:: $type

   Returns a string that specifies the :ref:`BSON type
   <bson-types>` of the argument.

   `$type` has the following :ref:`operator expression
   syntax <agg-quick-ref-operator-expressions>`:

   .. code-block:: javascript

      { $type: <expression> }

   The argument can be any valid :ref:`expression
   <aggregation-expressions>`.

.. seealso::

   - `$isNumber` - checks if the argument is a number.
   - `$type (Query)` - filters fields based on BSON type.

## Behavior

### ``$type``

Unlike the `$type` query operator, which matches array
elements based on their BSON type, the `$type`
aggregation operator does not examine array elements. Instead,
when passed an array as its argument, the ``$type`` aggregation
operator returns the type of the argument, i.e. ``"array"``.

If the argument is a field that is missing in the input document,
`$type` returns the string ``"missing"``.

The following table shows the `$type` output for several
common types of expressions:

> **Note:** 

   In the case of a literal array such as ``[ 1, 2, 3 ]``,
   enclose the expression in an outer set
   of array brackets to prevent MongoDB from parsing
   ``[ 1, 2, 3 ]`` as an
   `argument list`
   with three arguments (``1, 2, 3``). Wrapping the array
   ``[ 1, 2, 3 ]`` in a `$literal` expression
   achieves the same result.

   See :ref:`operator expression syntax forms
   <agg-quick-ref-operator-expressions>` for more information.

### Available Types

If the argument is a field that is missing in the input document,
`$type` returns the string ``"missing"``.

## Example

This example uses a :term:`collection <collection>` named ``coll`` with
the following :term:`documents <document>`:

code-examples/tested/command-line/mongosh/aggregation/expressions/type/load-data.js
   :language: shell
   :copyable: true
   :category: syntax example

The following aggregation operation uses the ``$type``
operator to display the type of field ``a`` for all documents
as part of the `$project` stage.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/type/projection.js
   :language: shell
   :category: syntax example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/type/projection-output.sh
   :visible: false
   :language: shell
```

.. _missing-type-existence-check:

### Existence Check

`Expressions` do not support the `$exists`
operator. To evaluate whether or not a field exists in an expression, you can
use the ``missing`` type.

The following aggregation operation uses the ``missing`` type to add an ``a``
field to documents from the ``coll`` collection above that are missing the
``a`` field. Notice that a document where ``a: null`` is not the same as a
document where the ``a`` field is missing.

```javascript
.. input:: /code-examples/tested/command-line/mongosh/aggregation/expressions/type/missing-field.js
   :language: shell
   :category: syntax example

.. output:: /code-examples/tested/command-line/mongosh/aggregation/expressions/type/missing-output.sh
   :visible: false
   :language: shell
   :emphasize-lines: 7-8
```
