# Performance engineering

Measure before optimizing. Agree on relevant workloads and targets during planning (latency, throughput, memory, bundle size, UI responsiveness, model inference cost, DB query time or startup). Avoid arbitrary enterprise targets for a small project.

- Establish a repeatable baseline with representative safe inputs, environment, versions and measurement method. Use profiler, browser performance tools, query plans or load tests only with appropriate authorization. Do not load-test production or third-party systems without permission.
- Identify measured bottlenecks: slow queries/indexes, network waterfalls, large assets/bundles, excessive re-renders, memory/CPU, serialization, blocking I/O, model cost or external rate limits. Prioritize by impact and effort.
- Propose a focused optimization; preserve correctness, security, accessibility and approved UI. Avoid premature caches, concurrency, distributed components or complexity. Consider cache invalidation, resource limits, pagination, compression/lazy loading and batching only when justified.
- Repeat measurements under comparable conditions; run correctness and regression checks. Record baseline vs after, method, variability, trade-offs and whether target is met. No invented benchmarks or claims from a build alone.

If tools or workload data are unavailable, mark performance unverified and propose a reproducible manual measurement. Critical missed targets block phase verification unless the requirement is explicitly revised and approved; never silently redefine the target.
