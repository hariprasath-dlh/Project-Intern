# Deployment and DevOps

## Plan and authorize

Compare compatible hosting/distribution platforms by runtime, DB support, region, reliability, security, scalability, quotas, cost, maintenance and ease of deployment. Verify current official pricing/free-tier limits, credit card/overage rules, sleep/expiry, bandwidth and data retention. Honor zero-cost constraints and budget cap; never create resources or incur costs without explicit approval. A Git push is not authorization to deploy.

Choose dev/test/staging/production environments as needed; use separate data and credentials, validated configuration, safe environment templates and startup checks. Use containerization/Docker, infrastructure automation and CI/CD only when justified and approved. Do not add Kubernetes or complex pipelines by default. For relevant CI, configure automated lint, tests and build, least-privilege permissions, protected secrets, trusted/pinned dependencies/actions and approval-controlled deploy jobs. Verify CI triggers before pushing.

## Readiness and release

- Verify requirement traceability, build, tests, dependency/security review, config, database migrations, applicable performance/health checks and integration. Establish rollback/recovery and backup plan, safe test data, deployment steps and estimated cost. If critical checks fail or cannot be run, block deployment until resolved or approved requirements revised.
- Present exact target/environment, commands or actions, resources, cost and risks. Wait for explicit authorization before live deployment, cloud resource creation, DNS changes, migrations on production or paid operations. Never expose credentials in scripts/logs/docs.
- Execute only approved steps; capture actual deployment output and status. Verify live URL/endpoint, health, core flows, auth, configuration, migrations and monitoring where applicable. Do not mistake successful build or deploy command for live verification. If access is absent, give reproducible user-run steps and mark deployment not performed/unverified.
- Plan risk-appropriate structured logs, metrics, error tracking, alerts, health checks, data backups and restore tests, rollback or forward recovery. Explain operational ownership and maintenance. Keep secrets and personal data out of logs.

Report actual environment, release version, verification evidence, remaining issues, rollback instructions, and actual/estimated costs separately. For non-deployed assignments or libraries, mark deployment N/A with approval and verify packaging or local delivery instead.
