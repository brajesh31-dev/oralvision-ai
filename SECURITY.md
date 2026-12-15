# Security policy

Use GitHub private vulnerability reporting when enabled. Contact the maintainer through the GitHub profile if private reporting is unavailable. Keep patient details, signed media links and credentials out of public issues.

Use synthetic data for development. The API hashes passwords and integration keys, supports session revocation, and issues short-lived signed media URLs. Inference requires a digest-verified checkpoint loaded with PyTorch weights-only deserialization. Deploy with an explicit CORS allowlist, protected storage, HTTPS, and a unique `ORALAID_SECRET_KEY`.

Security automation runs dependency and source checks. Address findings before evaluating this software for sensitive research data.

## API-key digest upgrade

New keys use a versioned, service-bound scrypt digest. Lookups are rate-limited before derivation, and the service limits the number of simultaneous derivations. Keep `ORALAID_SECRET_KEY` stable across deployments that use API keys; changing it invalidates keyed credentials as well as active sessions. An instance using an ephemeral development secret does not issue API keys. Plaintext keys are still returned only once at creation.

Existing SHA-256 records from the published prerelease remain usable during the compatibility period. The interim HMAC implementation was not versioned or deployed as part of the public demo. The first successful use on an instance with a persistent secret upgrades that stored record without changing the caller's token. The compatibility lookup remains until every old key record has migrated or a maintainer has explicitly rotated the remaining keys. Do not revoke keys, rotate the service secret, or remove legacy verification as part of a documentation-only release. A plain database copy does not provide enough information to reissue a lost plaintext key.
