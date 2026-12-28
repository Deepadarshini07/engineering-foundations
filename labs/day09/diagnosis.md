# Day 9 - Docker Compose, Networking and Persistence

## Objective
To operate a multi-service Docker application and understand networking and data persistence.

## Services
- KnowledgePilot: API application running on port 8000.
- Gateway: Nginx service running on port 8080.

## What I Practised
1. Validated Docker Compose configuration.
2. Built and started two services.
3. Tested the health endpoint through Nginx.
4. Checked gateway logs and Docker networks.
5. Restarted the services and checked health.
6. Created a named Docker volume.
7. Tested persistence using a temporary Alpine container.
8. Practised an HTTP 502 error using an incorrect Nginx upstream.
9. Restored the original Nginx configuration.
10. Safely stopped the Compose stack.

## Networking Diagram

Browser / Client
       |
       v
127.0.0.1:8080
       |
       v
Nginx Gateway
       |
       v
knowledgepilot:8000
       |
       v
KnowledgePilot API

Direct API access: 127.0.0.1:8000

## Evidence to Record
- Merged Compose configuration: [Record result]
- Two running services: [Record result]
- Gateway health response: [Record actual HTTP status]
- Direct API health response: [Record actual HTTP status]
- Volume persistence output: [Record actual output]
- Controlled failure: [Record actual HTTP status]
- Recovery result: [Record actual HTTP status]

## What I Learned
Docker Compose manages multiple services using a YAML configuration.
Services can communicate through their service names on an internal network.
Nginx acts as a gateway to the KnowledgePilot API.
Named volumes preserve data even after temporary containers are removed.

## Conclusion
I practised Docker Compose, service networking, gateway troubleshooting and volume persistence.
