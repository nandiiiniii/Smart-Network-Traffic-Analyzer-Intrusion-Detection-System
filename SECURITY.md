# Security Policy

SNTA-IDS is a cybersecurity project and should be deployed with care.

## Reporting Vulnerabilities

Please report security issues privately to the project maintainer before opening a public issue. Include:

- Affected component
- Reproduction steps
- Expected and actual behavior
- Potential impact
- Suggested mitigation, if known

## Deployment Security Checklist

- Replace every sample secret in `.env`.
- Use strong PostgreSQL and Redis credentials.
- Restrict CORS origins to trusted frontend domains.
- Run packet capture with the minimum privileges required by your operating system.
- Keep packet captures and CICIDS2017-derived datasets out of public commits if they contain sensitive data.
- Terminate HTTPS at Nginx or a cloud load balancer.
- Rotate JWT signing secrets if they are exposed.
- Restrict AWS EC2 security groups to required ports only.
