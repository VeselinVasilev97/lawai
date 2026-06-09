# 10 Security and Legal Considerations

## Important disclaimer

This project provides legal information and research assistance. It should not present itself as a licensed legal advisor unless operated under appropriate legal supervision.

## Data sources

Prefer official and lawful sources:

- official court portals
- official public registers
- official legislation sources
- data obtained through public-sector information reuse procedures

Do not copy proprietary databases, annotations, summaries, or comments from competitors.

## Personal data

Court acts may contain personal data even when intended to be anonymized.

Implement:

- personal data detection later
- review workflow for sensitive documents
- access controls
- deletion workflow
- audit logs

## User data

If users upload contracts or case files, treat them as confidential.

Implement before production:

- authentication
- per-user access control
- encrypted backups
- upload limits
- audit logs
- data retention policy

## AI safety rules

The model must not:

- invent court decisions
- invent legal articles
- guarantee legal outcomes
- claim to replace a lawyer
- answer without sources when sources are required

## Production requirements

Before commercial launch:

- legal review of data sourcing
- privacy policy
- terms of service
- GDPR review
- security review
- logging and monitoring
- human escalation path
