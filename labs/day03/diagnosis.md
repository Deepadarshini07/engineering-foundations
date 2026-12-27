DAY 3 - NETWORKING, DNS, PORTS AND HTTP

1. ip -br address
Used to check network interfaces and IP addresses.

2. ip route
Used to check network routes.

3. getent hosts localhost
Used to check local DNS resolution.

4. curl -i http://127.0.0.1:8765/
Used to test the local HTTP server.
Expected result: HTTP 200 OK.

5. curl -i http://127.0.0.1:8765/no-such-page
Used to test a missing webpage.
Expected result: HTTP 404.

6. ss -lnt
Used to check listening TCP ports.

7. Connection refused
Occurs when no service is listening on the requested port.

CONCLUSION:
I learned about IP addresses, DNS, TCP ports and HTTP status codes.
I tested a local web server and identified different network errors.
