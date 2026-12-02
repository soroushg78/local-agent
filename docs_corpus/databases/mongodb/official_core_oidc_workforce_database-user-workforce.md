.. _database-user-workforce:

# Authorize Users with Workforce Identity Federation

You can add a database user to MongoDB using Workforce authentication. 
This process allows your organization’s |idp-abbr| to manage user 
access, ensuring secure and centralized authentication for database 
operations.

## Before you Begin

- You must `workforce-external-provider`. 
- You must `configure-oidc`.

> **Note:** 

   Your :parameter:`oidcIdentityProviders` configuration determines the 
   approach you must take to authorize users:

   - If the ``useAuthorizationClaim`` field is set to ``false`` to enable 
     internal authorization, authorize users with user IDs.

   - If the field is set to ``true``, authorize users with |idp| 
     groups.

## Steps

      

## Next Steps

You can connect an application to MongoDB using Workforce Identity 
Federation in the following ways:

- :compass:`Compass </connect/#connect-with-openid-connect>`
- :mongosh:`MongoDB Shell </connect/#connect-with-openid-connect>`

  For more details on MongoDB Shell OIDC options, see :mongosh:`Authentication 
  Options </reference/options/#std-option-mongosh.--oidcFlows>`

## Learn More

- `workforce`
- `workload`
