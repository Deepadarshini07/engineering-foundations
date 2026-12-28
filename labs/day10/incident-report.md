# Day 10 – Integrated Production-Style Troubleshooting

**Name:** Deepadarshini  
**Register Number:** URK24CS1237  
**Course:** Engineering Foundations

## 1. Objective
To identify a gateway failure, investigate the cause, restore the service and verify successful recovery.

## 2. Baseline verification
- Python tests: [Enter actual test result]
- Docker Compose configuration: [Passed / Failed]
- Initial gateway health check: [Enter actual HTTP status]

## 3. Incident description
A controlled fault was introduced using the supplied bad Nginx configuration.

**Impact:** The gateway could not correctly forward requests to the KnowledgePilot API.

**Expected failure:** HTTP 502 Bad Gateway.

## 4. Investigation
Commands used:
- `docker compose logs --tail=30 gateway`
- `diff -u labs/day10/gateway-good.conf infra/nginx/default.conf`

**Root cause:** [Record the incorrect upstream port shown in the faulty configuration.]

## 5. Recovery
Restored the original configuration from the backup.

Recovery command:

`cp ~/Docker/labs/day10/gateway-good.conf infra/nginx/default.conf`

Recreated the gateway and tested the health endpoint.

**Recovery result:** [Enter actual HTTP status.]

## 6. Verification
- Gateway logs checked.
- Gateway configuration restored.
- Health endpoint tested again.
- Docker services stopped safely.

## 7. Time taken
[Enter the actual time taken.]

## 8. Preventive measures
- Keep a backup before changing configurations.
- Validate configuration before deployment.
- Check gateway logs when requests fail.
- Verify the health endpoint after recovery.
- Avoid making unnecessary changes during troubleshooting.

## 9. Learning outcome
I learned how to investigate a gateway failure, identify its root cause, restore the original configuration and verify service recovery.
