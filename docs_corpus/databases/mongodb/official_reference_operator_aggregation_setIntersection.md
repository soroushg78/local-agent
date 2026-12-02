=======================================

# $setIntersection  (expression operator)

## Definition

.. expression:: $setIntersection

   Takes two or more arrays and returns an array that contains the
   elements that appear in every input array.

   `$setIntersection` has the following syntax:

   .. code-block:: javascript

      { $setIntersection: [ <expression1>, <expression2>, ... ] }

   The arguments can be any valid :ref:`expression
   <aggregation-expressions>` if they each resolve to an array. For
   more information on expressions, see
   `aggregation-expressions`.

## Behavior

.. |set-operator-name| replace:: `$setIntersection`

.. including files define |set-operator-name|

|set-operator-name| performs set operation on arrays, treating arrays
as sets. If an array contains duplicate entries, |set-operator-name|
ignores the duplicate entries. |set-operator-name| ignores the order of
the elements.

.. set-output

|set-operator-name| filters out duplicates in its result to output an
array that contains only unique entries. The order of the elements in
the output array is unspecified.

If no intersections are found (i.e. the input arrays contain no common
elements), `$setIntersection` returns an empty array.

## Examples

This section contains examples that show the use of ``$setIntersection``
with collections.

### Elements Array Example

Consider an ``flowers`` collection with the following documents:

```javascript
db.flowers.insertMany( [
   { "_id" : 1, "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ "rose", "orchid" ] },
   { "_id" : 2, "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ "orchid", "rose", "orchid" ] },
   { "_id" : 3, "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ "rose", "orchid", "jasmine" ] },
   { "_id" : 4, "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ "jasmine", "rose" ] },
   { "_id" : 5, "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ ] },
   { "_id" : 6, "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ [ "rose" ], [ "orchid" ] ] },
   { "_id" : 7, "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ [ "rose", "orchid" ] ] },
   { "_id" : 8, "flowerFieldA" : [ ], "flowerFieldB" : [ ] },
   { "_id" : 9, "flowerFieldA" : [ ], "flowerFieldB" : [ "rose" ] }
] )
```

The following operation uses the `$setIntersection`
operator to return an array of elements common to both the ``flowerFieldA``
array and the ``flowerFieldB`` array:

```javascript
db.flowers.aggregate(
   [
     { $project: { flowerFieldA: 1, flowerFieldB: 1, commonToBoth: { $setIntersection: [ "$flowerFieldA", "$flowerFieldB" ] }, _id: 0 } }
   ]
)
```

The operation returns the following results:

```javascript
{ "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ "rose", "orchid" ], "commonToBoth" : [ "orchid", "rose" ] }
{ "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ "orchid", "rose", "orchid" ], "commonToBoth" : [ "orchid", "rose" ] }
{ "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ "rose", "orchid", "jasmine" ], "commonToBoth" : [ "orchid", "rose" ] }
{ "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ "jasmine", "rose" ], "commonToBoth" : [ "rose" ] }
{ "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ ], "commonToBoth" : [ ] }
{ "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ [ "rose" ], [ "orchid" ] ], "commonToBoth" : [ ] }
{ "flowerFieldA" : [ "rose", "orchid" ], "flowerFieldB" : [ [ "rose", "orchid" ] ], "commonToBoth" : [ ] }
{ "flowerFieldA" : [ ], "flowerFieldB" : [ ], "commonToBoth" : [ ] }
{ "flowerFieldA" : [ ], "flowerFieldB" : [ "rose" ], "commonToBoth" : [ ] }
```

.. _setIntersection-user-roles-system-variable-example:

### Retrieve Documents for Roles Granted to the Current User

Starting in MongoDB 7.0, you can use the new :variable:`USER_ROLES`
system variable to return user `roles`.

The scenario in this section shows users with various roles who have
limited access to documents in a collection containing budget
information.

The scenario shows one possible use of ``USER_ROLES``. The ``budget``
collection contains documents with a field named ``allowedRoles``. As
you'll see in the following scenario, you can write queries that compare
the user roles found in the ``allowedRoles`` field with the roles
returned by the ``USER_ROLES`` system variable.

> **Note:** 

   For another ``USER_ROLES`` example scenario, see
   `create-view-user-roles-system-variable-medical-example`. That
   example doesn't store the user roles in the document fields, as is
   done in the following example.

For the budget scenario in this section, perform the following steps to
create the roles, users, and ``budget`` collection:

.. procedure::
   :style: normal

   .. step:: Create the roles

      Run:

      .. code-block:: javascript

         db.createRole( { role: "Marketing", roles: [], privileges: [] } )
         db.createRole( { role: "Sales", roles: [], privileges: [] } )
         db.createRole( { role: "Development", roles: [], privileges: [] } )
         db.createRole( { role: "Operations", roles: [], privileges: [] } )

   .. step:: Create the users

      Create users named ``John`` and ``Jane`` with the required roles.
      Replace the ``test`` database with your database name.

      .. code-block:: javascript

         db.createUser( {
            user: "John",
            pwd: "jn008",
            roles: [
               { role: "Marketing", db: "test" },
               { role: "Development", db: "test" },
               { role: "Operations", db: "test" },
               { role: "read", db: "test" }
            ]
         } )

         db.createUser( {
            user: "Jane",
            pwd: "je009",
            roles: [
               { role: "Sales", db: "test" },
               { role: "Operations", db: "test" },
               { role: "read", db: "test" }
            ]
         } )

   .. step:: Create the collection

      Run:

      .. code-block:: javascript

         db.budget.insertMany( [
            {
               _id: 0,
               allowedRoles: [ "Marketing" ],
               comment: "For marketing team",
               yearlyBudget: 15000
            }, 
            {
               _id: 1,
               allowedRoles: [ "Sales" ],
               comment: "For sales team",
               yearlyBudget: 17000,
               salesEventsBudget: 1000
            },
            {
               _id: 2,
               allowedRoles: [ "Operations" ],
               comment: "For operations team",
               yearlyBudget: 19000,
               cloudBudget: 12000
            },
            {
               _id: 3,
               allowedRoles: [ "Development" ],
               comment: "For development team",
               yearlyBudget: 27000
            }
         ] )

Perform the following steps to retrieve the documents accessible to
``John``:

.. procedure::
   :style: normal

   .. step:: Log in as John

      .. include:: /includes/user-roles-system-variable-example-login-john.rst

   .. step:: Retrieve the documents

      .. include:: /includes/user-roles-system-variable-example-description-start.rst

      .. include:: /includes/user-roles-system-variable-example-pipeline.rst

      .. include:: /includes/user-roles-system-variable-example-description.rst

   .. step:: Examine the documents

      .. include:: /includes/user-roles-system-variable-example-output-john.rst

Perform the following steps to retrieve the documents accessible to
``Jane``:

.. procedure::
   :style: normal

   .. step:: Log in as Jane

      .. include:: /includes/user-roles-system-variable-example-login-jane.rst

   .. step:: Retrieve the documents

      .. include:: /includes/user-roles-system-variable-example-description-start.rst

      .. include:: /includes/user-roles-system-variable-example-pipeline.rst

   .. step:: Examine the documents

      .. include:: /includes/user-roles-system-variable-example-output-jane.rst
