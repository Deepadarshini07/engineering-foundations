# Day 3 – Networking, DNS, Ports and HTTP

## Network commands
```bash
ip -br address
ip route
getent hosts localhost
getent hosts example.org || true
```

## Create folder
```bash
cd ~/Docker
mkdir -p labs/day03
ls labs
```

## Start HTTP server
```bash
python3 -m http.server 8765 --bind 127.0.0.1 > labs/day03-http.log 2>&1 &
echo $! > labs/day03-http.pid
```

## Test HTTP
```bash
curl -i http://127.0.0.1:8765/
curl -i http://127.0.0.1:8765/no-such-page
curl -I http://127.0.0.1:8765/
```

## Check port
```bash
ss -lnt | grep 8765
```

## Test external connection
```bash
curl -I --max-time 5 https://example.org || true
```

## Stop server and test connection refused
```bash
kill "$(cat labs/day03-http.pid)"
curl --max-time 5 -i http://127.0.0.1:8765/
```
