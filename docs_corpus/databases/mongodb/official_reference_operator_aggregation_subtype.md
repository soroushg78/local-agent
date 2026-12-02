==============================

# $subtype (expression operator)

## Definition

.. versionadded:: 8.3

.. expression:: $subtype 

   Returns the subtype of a given value as an integer.

## Syntax

`$subtype` has the following syntax:

```javascript
{ $subtype: <expression> }
```

The ``<expression>`` can be any valid :ref:`expression
<aggregation-expressions>` that contains a subtype. 

> **Note:** 

   In MongoDB 8.3, the only expression that contains a subtype is a
   :bsontype:`BinData <data_binary>` expression. 

## Behavior

### Null or Missing Values

``$subtype`` operations on null or missing values return ``null``. 

### Unaccepted Expressions

``$subtype`` operations on expressions that do not have a subtype return an
error. 

### BinData Output

``$subtype`` operations on  :bsontype:`BinData <data_binary>` expressions return
the binary subtype of the expression. For more information, see
`binData-subtype`. 

## Example

Use the `BinData()` constructor to create a ``bdata`` variable.

```javascript
var bdata = BinData(0, "gf1UcxdHTJ2HQ/EGQrO7mQ==")
```

The following operation outputs the subtype of the bdata object:

```javascript
{ $subtype: bdata }
```

The expression returns ``0``. 

## Learn More

- `server-binData-method`
- `Binary.createFromBase64`
