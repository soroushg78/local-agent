.. _manage-users-and-roles:

# Manage Users and Roles on Self-Managed Deployments

The following examples cover user and role management under
the MongoDB authorization model for self-managed deployments. To
create a user, see `create-users`.

## Prerequisites

If you have `enabled access control` 
for your deployment, you must authenticate as a user with the required 
privileges specified in each section. To perform the operations listed 
in this tutorial, user administrators require the 
:authrole:`userAdminAnyDatabase` role, or :authrole:`userAdmin` role 
in the specific databases. For details on adding a user administrator 
as the first user, see :ref:`<enable-access-control>` 
   

.. _create-user-defined-role:

## Create a User-Defined Role

> **Note:** 
   
   To create user-defined roles in {+atlas+}, see 
   `add-mongodb-roles` in the {+atlas+} documentation.

MongoDB provides `built-in roles` for common
access patterns. If built-in roles don't cover your required
privileges, create a user-defined role.

Except for roles created in the ``admin`` database, a role can only
include privileges that apply to its database and can only inherit from
other roles in its database.

A role created in the ``admin`` database can include privileges that
apply to the ``admin`` database, other databases or to the
`cluster` resource, and can inherit from roles
in other databases as well as the ``admin`` database.

To create a new role, use the `db.createRole()` method,
specifying the privileges in the ``privileges`` array and the 
inherited roles in the ``roles`` array.

MongoDB uses the combination of the database name and the role 
name to uniquely define a role. Each role is scoped to the 
database in which you create the role, but MongoDB stores all 
role information in the :data:`admin.system.roles` collection in 
the ``admin`` database.

.. _define-roles-prereq:

## Prerequisites

To create a role in a database, you must have:

- the :authaction:`createRole` `action` on
  that `database resource`.

- the :authaction:`grantRole` `action` on
  that database to specify privileges for the new role as well as to
  specify roles to inherit from.

Built-in roles :authrole:`userAdmin` and
:authrole:`userAdminAnyDatabase` provide :authaction:`createRole` and
:authaction:`grantRole` actions on their respective :doc:`resources
</reference/resource-document>`.

To create a role with ``authenticationRestrictions`` specified, you
must have the :authaction:`setAuthenticationRestriction`
`action` on the
`database resource` which the role is
created.

To add custom user-defined roles with {+mongosh+}, see the 
following examples:

- `create-role-to-manage-ops`.
- `create-role-for-mongostat`.
- `create-role-for-system-views`.

.. _create-role-to-manage-ops:

## Create a Role to Manage Current Operations

The following example creates a role named ``manageOpRole`` which
provides only the privileges to run both `db.currentOp()` 
and `db.killOp()`. [#built-in-roles1]_

> **Note:** 

   Users do not need any specific privileges to view or kill their own 
   operations on `~bin.mongod` instances. See `db.currentOp()` 
   and `db.killOp()` for details.

.. [#built-in-roles1] 
   The built-in role :authrole:`clusterMonitor` also provides the
   privilege to run `db.currentOp()` along with other
   privileges, and the built-in role :authrole:`hostManager` 
   provides the privilege to run `db.killOp()` along with 
   other privileges.

.. _create-role-for-mongostat:

## Create a Role to Run ``mongostat``

The following example creates a role named ``mongostatRole`` that 
provides only the privileges to run `~bin.mongostat`.
[#built-in-roles2]_

.. [#built-in-roles2] The built-in role
   :authrole:`clusterMonitor` also provides the privilege to run
   `~bin.mongostat` along with other
   privileges.

.. _create-role-for-system-views:

## Create a Role to Drop ``system.views`` Collection across Databases

The following example creates a role named
``dropSystemViewsAnyDatabase`` that provides the privileges to 
drop the ``system.views`` collection in any database.

.. _modify-existing-user-access:

## Modify Access for an Existing User

> **Note:** 

   To modify an existing database user's roles in {+atlas+}, 
   see :ref:`<modify-mongodb-users>` in the {+atlas+} documentation.

.. _assign-role-to-user-prereq:

### Prerequisites

- .. include:: /includes/access-grant-roles.rst

- .. include:: /includes/access-revoke-roles.rst

- .. include:: /includes/access-roles-info.rst

### Procedure

## Modify the Password for an Existing User

> **Note:** 

   To modify an existing {+atlas+} user's password, see 
   :ref:`<modify-mongodb-users>` in the {+atlas+} documentation.

.. _change-password-prereq:

### Prerequisites

To modify the password of another user on a database, you must have the
:authaction:`changePassword` `action`
on that database.

### Procedure

.. seealso::

   :ref:`<change-password-custom-data>`

## View a User's Roles

> **Note:** 
   
   To view a user's roles in {+atlas+}, see 
   :ref:`<view-mongodb-users>` in the {+atlas+}
   documentation.

### Prerequisites

To view another user's information, you must have the
:authaction:`viewUser` `action` on the
other user's database.

Users can view their own information.

### Procedure

## View a Role's Privileges

> **Note:** 

   To view a role's privileges in {+atlas+}, see 
   :ref:`<view-mongodb-roles>` in the {+atlas+} documentation.

### Prerequisites

To view a role's information, you must be either explicitly granted the
role or must have the :authaction:`viewRole` :ref:`action
<security-user-actions>` on the role's database.

### Procedure
