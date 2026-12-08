# Security policy

Use GitHub private vulnerability reporting when enabled. Contact the maintainer through the GitHub profile if private reporting is unavailable. Keep patient details, signed media links and credentials out of public issues.

Use synthetic data for development. The API hashes passwords and integration keys, supports session revocation, and issues short-lived signed media URLs. Inference requires a digest-verified checkpoint loaded with PyTorch weights-only deserialization. Deploy with an explicit CORS allowlist, protected storage, HTTPS, and a unique `ORALAID_SECRET_KEY`.

Security automation runs dependency and source checks. Address findings before evaluating this software for sensitive research data.
