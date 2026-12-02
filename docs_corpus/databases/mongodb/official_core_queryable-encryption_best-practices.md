.. _in-use-encryption-best-practices:

# Best Practices for In-Use Encryption

Use these recommendations to harden production deployments that use
`{+qe+}` or
`{+csfle+} ({+csfle-abbrev+})`.

## Validate and Enforce Encryption Schemas

Configure client-side schemas instead of relying on the
remote schema from the server. Specify the ``encryptedFieldsMap``
option for {+qe+} or the ``schemaMap`` option for {+csfle-abbrev+} in
your client connection configuration. Client-side schemas catch the
most common failure, where an application incorrectly sends a field in 
plaintext. For risks of remote schemas, see
`Security Considerations`.

{+qe+} requires a server-side encryption schema by default. For
{+csfle-abbrev+} collections, you must configure server-side encryption schema
enforcement. Server-side enforcement rejects any write where a protected field
isn't encrypted. This is a second safeguard against a client sending plaintext 
writes. To learn how to configure server-side schema enforcement, see
`Schema Validation` for {+qe+} or
`CSFLE Server-Side Field Level Encryption Enforcement`
for {+csfle-abbrev+}.

## Securely Manage Encryption Keys

### Use Short-Lived {+kms-abbr+} Credentials

Whenever possible, authenticate to your KMS with assumed roles
and short-term session tokens instead of long-lived credentials. For
example, on {+aws-long+}, use instance credentials rather than IAM user
access keys. Drivers that support {+qe+} and {+csfle-abbrev+} can fetch
temporary AWS credentials automatically. If you must use long-lived
KMS access keys, rotate them frequently.

To review credential management for your KMS, see
`Amazon Web Services KMS`,
`Azure Key Vault`, or
`Google Cloud Platform KMS`.

### Separate KMS Privileges

Strictly separate the privileges of KMS key administrators
from the KMS credentials that your application uses. Key
administrators can create, revoke, and delete keys and manage
KMS access policies. Grant your application a role that allows
only encrypt and decrypt actions for the single {+cmk-long+} that it
uses.

### Audit Key Usage

If you use {+atlas+} with a cloud KMS provider, enable audit
logging for {+cmk-long+} usage. AWS KMS, {+gcp-kms-abbr+}, and
{+azure-kv+} offer audit tooling, such as 
`AWS CloudTrail <https://aws.amazon.com/cloudtrail/>`__.
Monitor the logs, and consider adding key operations to the allowlist at the
API level.

If you use a self-managed KMS, an HSM, or a KMIP server such
as HashiCorp Vault, export key audit logs off the host. Store the logs
in immutable storage and monitor them.

### Back Up Keys Before Rotation

Take a full backup of your {+key-vault-long+} before you rotate your
{+dek-long+}s by rewrapping them with a new {+cmk-long+}.

To learn how to rotate keys, see :ref:`Rotate and Rewrap Encryption
Keys <qe-fundamentals-manage-keys>` for {+qe+} or
`field-level-encryption-data-key-manage` for {+csfle-abbrev+}.

To learn about backup strategies, see `backup-methods`.

## Use Private Network Connectivity

Whenever possible, connect your {+qe+} or {+csfle-abbrev+}-enabled
application and your {+atlas+} cluster over private networks. Use VPC
peering or a private endpoint rather than public internet.

To learn more, see the {+atlas+} documentation on `VPC peering
<https://www.mongodb.com/docs/atlas/security-vpc-peering/>`__ and
`private endpoints
<https://www.mongodb.com/docs/atlas/security-private-endpoint/>`__.

## Reuse Client Connections

Keep a long-lived ``MongoClient`` per process or pod, rather than
creating one per request or invocation. If your workload runs on AWS
Lambda, initialize the client outside the handler so warm invocations
can reuse it.

To learn more about connection management, see
`connection-pool-overview`.

## Audit Encryption Coverage

Periodically audit your encrypted clusters to confirm that sensitive
fields remain protected. Use centralized audit scripts that call
`db.getCollectionInfos()` to query collection metadata across
every database in one pass:

- For {+qe+} collections, verify that the ``options.encryptedFields``
  document still marks the expected fields for encryption.

- For {+csfle-abbrev+} collections, verify that the
  ``options.validator.$jsonSchema`` document still marks the expected
  fields with the ``encrypt`` keyword. To learn how to view a
  collection's validation rules, see
  `schema-view-validation-rules`.

## Harden Self-Managed Hosts

If you run {+csfle-abbrev+} on a self-managed deployment outside of a
cloud provider, enable volume encryption on both the database host and
the application host. On the application side, use a secrets manager,
such as HashiCorp Vault, to manage access to key services. Do not use
static or hard-coded access tokens in production applications.

## Learn More

- `Security Considerations`
- `qe-fundamentals-kms-providers`
- `qe-reference-keys-key-vaults`
- `qe-features`
- `csfle-features`
