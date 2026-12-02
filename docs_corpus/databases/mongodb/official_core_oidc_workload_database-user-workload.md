.. _database-user-workload:

# Authorize Users with Workload Identity Federation

You can add a database user to MongoDB using Workload Identity Federation. 
This approach enables your organization’s |idp| to manage 
user access, ensuring secure, centralized authentication for database 
operations.

## Before you Begin

- You must `workload-external-provider`. 
- You must `configure-mongodb-workload`.

> **Note:** 

   Your :parameter:`oidcIdentityProviders` configuration determines the 
   approach you must take to authorize users:

   - If the ``useAuthorizationClaim`` field is set to ``false`` to enable 
     internal authorization, authorize users with user IDs.

   - If the field is set to ``true``, authorize users with |idp| 
     groups.

## Steps

      

## Next Steps

You can connect an application to MongoDB using Workload Identity 
Federation with the following supported drivers:

- :driver:`Java </java/sync/current/fundamentals/enterprise-auth/#std-label-mongodb-oidc>`
- :driver:`Kotlin </kotlin/coroutine/upcoming/fundamentals/enterprise-auth/#std-label-kotlin-oidc>`
- :driver:`Node.js </node/current/fundamentals/authentication/enterprise-mechanisms/#mongodb-oidc>`
- `PyMongo <https://www.mongodb.com/docs/languages/python/pymongo-driver/security/enterprise-authentication/#mongodb-oidc>`__
- :driver:`TypeScript </typescript>`
- :driver:`C# </csharp/current/fundamentals/enterprise-authentication/#std-label-csharp-mongodb-oidc>`
- :driver:`Go </go/current/fundamentals/enterprise-auth/#mongodb-oidc>`
- `Rust`
- :website:`Scala </docs/languages/scala/scala-driver/>`

## Learn More

- `workload`
- `workforce`
