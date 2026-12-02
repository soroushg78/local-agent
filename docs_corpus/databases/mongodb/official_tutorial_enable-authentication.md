.. _enable-access-control:

# Enable Access Control on Self-Managed Deployments

                 

.. dismissible-skills-card::
   :skill: Secure MongoDB Self-Managed: AuthN and AuthZ
   :url: https://learn.mongodb.com/skills/?openTab=security

> **Note:** 
 
   .. include:: /includes/LDAP-deprecated-introduction.rst

   To learn about alternative authentication methods, see
   `ldap-deprecation`.

Enabling access control on a MongoDB deployment enforces authentication.
With access control enabled, users must authenticate and can only
perform actions permitted by their assigned roles.

.. |page-topic| replace:: :atlas:`configure authentication in the UI </atlas-ui-authentication/>`

> **Note:** 

   You can't disable access control in {+atlas+}.

## Access Control Resources

To enable access control for a standalone instance, see the
following resources:

- `/tutorial/configure-scram-client-authentication`
- `/tutorial/configure-x509-client-authentication`
- `/tutorial/control-access-to-mongodb-with-kerberos-authentication`
- `/tutorial/control-access-to-mongodb-windows-with-kerberos-authentication`
- `/tutorial/kerberos-auth-activedirectory-authz`
- `/tutorial/configure-ldap-sasl-activedirectory`
- `/tutorial/configure-ldap-sasl-openldap`
- `/tutorial/authenticate-nativeldap-activedirectory`
- `/core/oidc/security-oidc`

To enable access control for a :doc:`replica set
</replication>` or a :ref:`sharded cluster
<sharding-sharded-cluster>`, see the following resources:

- `/tutorial/deploy-replica-set-with-keyfile-access-control`
- `/tutorial/enforce-keyfile-access-control-in-existing-replica-set`
- `/tutorial/enforce-keyfile-access-control-in-existing-replica-set-without-downtime`
- `/tutorial/deploy-sharded-cluster-with-keyfile-access-control`
- `/tutorial/enforce-keyfile-access-control-in-existing-sharded-cluster`
- `/tutorial/enforce-keyfile-access-control-in-existing-sharded-cluster-no-downtime`
- `/tutorial/control-access-to-mongodb-with-kerberos-authentication`
- `/tutorial/control-access-to-mongodb-windows-with-kerberos-authentication`
- `/tutorial/kerberos-auth-activedirectory-authz`
- `/tutorial/configure-ldap-sasl-activedirectory`
- `/tutorial/configure-ldap-sasl-openldap`
- `/tutorial/authenticate-nativeldap-activedirectory`

## Next Steps

To create additional users, see `/tutorial/create-users`.

To manage users, assign roles, and create custom roles, see
`/tutorial/manage-users-and-roles`.
