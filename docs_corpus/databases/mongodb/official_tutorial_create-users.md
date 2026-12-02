.. _create-users:

# Create a User on Self-Managed Deployments

.. dismissible-skills-card::
   :skill: Secure MongoDB Self-Managed: AuthN and AuthZ
   :url: https://learn.mongodb.com/skills/?openTab=security

With access control enabled, users must identify themselves.
Grant each user one or more `roles`. A role grants
a user `privileges` to perform certain :ref:`actions
<security-user-actions>` on MongoDB :ref:`resources
<resource-document>`.

Each application and user of a MongoDB system should map to a distinct
user. This principle of *access isolation* facilitates access revocation
and ongoing user maintenance. To ensure a system of :term:`least
privilege`, only grant the minimal set of privileges required to a user.

The user information on this page applies to self-managed deployments hosted in 
all of the following environments:

- `MongoDB Enterprise`: The
  subscription-based, self-managed version of MongoDB
- `MongoDB Community`: The
  source-available, free-to-use, and self-managed version of MongoDB

To learn how to create database users on a MongoDB Atlas deployment,
see `mongodb-users`.

.. _add-user-prereq:

## Prerequisites

To be able to create users, you need to:

- `enable access control`
- `create a user administrator`

For routine user creation, you must possess the following permissions:

- To create a new user in a database, you must have the
  :authaction:`createUser` `action` on
  that `database resource`.

- To grant roles to a user, you must have the :authaction:`grantRole`
  `action` on the role's database.

The :authrole:`userAdmin` and
:authrole:`userAdminAnyDatabase` built-in roles provide
:authaction:`createUser` and :authaction:`grantRole` actions on their
respective `resources`.

.. _create-user-procedure:

## Steps

> **Note:** 

   The following procedures use `authentication-scram`
   authentication. For information on other authentication
   mechanisms, see `create-users-examples`.

To configure database users for your self-managed MongoDB Enterprise 
or MongoDB Community deployment, follow these steps:

.. seealso::

   `/tutorial/manage-users-and-roles`

.. _create-users-examples:
.. _add-new-user:

## Additional Examples

### Username/Password Authentication

The following operation creates a user in the ``reporting``
database with the specified name, password, and roles.

> **Note:** 

   .. include:: /includes/extracts/mongosh-password-prompt.rst

```javascript
use reporting
db.createUser(
  {
    user: "reportsUser",
    pwd: passwordPrompt(),  // or cleartext password
    roles: [
       { role: "read", db: "reporting" },
       { role: "read", db: "products" },
       { role: "read", db: "sales" },
       { role: "readWrite", db: "accounts" }
    ]
  }
)
```

### Kerberos Authentication

For Kerberos authentication, you must add the Kerberos principal as the
username. You do not need to specify a password.

The following operation adds the Kerberos principal
``reportingapp@EXAMPLE.NET`` with read-only access to the ``records``
database:

```javascript
use $external
db.createUser(
    {
      user: "reportingapp@EXAMPLE.NET",
      roles: [
         { role: "read", db: "records" }
      ]
    }
)
```

.. seealso::

   For more information about setting up Kerberos authentication for
   your MongoDB deployment, see the following tutorials:

   - `/tutorial/control-access-to-mongodb-with-kerberos-authentication`
   - `/tutorial/control-access-to-mongodb-windows-with-kerberos-authentication`

### LDAP Authentication

> **Note:** 
 
   .. include:: /includes/LDAP-deprecated-introduction.rst

   To learn about alternative authentication methods, see
   `ldap-deprecation`.

For LDAP authentication, you must specify a username. You do not need
to specify the password, as that is handled by the LDAP service.

The following operation adds the ``reporting`` user with read-only
access to the ``records`` database:

```javascript
use $external
db.createUser(
    {
      user: "reporting",
      roles: [
         { role: "read", db: "records" }
      ]
    }
)
```

.. seealso::

   For more information about setting up LDAP authentication for
   your MongoDB deployment, see the following tutorials:

   - `/tutorial/configure-ldap-sasl-activedirectory`
   - `/tutorial/configure-ldap-sasl-openldap`

### X.509 Client Certificate Authentication

For X.509 Client Certificate authentication, you must add the value of
the ``subject`` from the client certificate as a MongoDB user. Each
unique X.509 client certificate corresponds to a single MongoDB user.
You do not need to specify a password.

The following operation adds the client certificate subject
``CN=myName,OU=myOrgUnit,O=myOrg,L=myLocality,ST=myState,C=myCountry``
user with read-only access to the ``records`` database.

```javascript
use $external
db.createUser(
    {
      user: "CN=myName,OU=myOrgUnit,O=myOrg,L=myLocality,ST=myState,C=myCountry",
      roles: [
         { role: "read", db: "records" }
      ]
    }
)
```

.. seealso::

   For more information about setting up X.509 Client Certificate
   authentication for your MongoDB deployment, see the following
   tutorials:

   - `/tutorial/configure-x509-client-authentication`

## Next Steps

To manage users, assign roles, and create custom roles for your
self-managed MongoDB Enterprise or MongoDB Community deployment, 
see `/tutorial/manage-users-and-roles`.
