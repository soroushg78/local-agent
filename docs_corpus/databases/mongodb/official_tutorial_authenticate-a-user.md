.. _authentication-auth-as-user:

# Authenticate a User with Self-Managed Deployments

.. dismissible-skills-card::
   :skill: Secure MongoDB Self-Managed: AuthN and AuthZ
   :url: https://learn.mongodb.com/skills/?openTab=security

To authenticate as a user, you must provide a username, password, and the 
:option:`authentication database <mongosh --authenticationDatabase>` associated 
with that user.

> **Note:** 

   It is not possible to switch between users in the same
   `~bin.mongosh` session. Authenticating as a different user
   means the session has the privileges of **both** authenticated
   users. To switch between users exit and relaunch
   `~bin.mongosh`.

Using `~bin.mongosh`, you can:

For examples using a MongoDB driver, see the :driver:`driver documentation </>`.
