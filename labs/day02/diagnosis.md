# Day 2 - Process Diagnosis

## 1. Stopped Process
A stopped process is no longer running.
It cannot respond to requests.

## 2. Wrong Port
A process may be running but listening on a different port.
The application may be unreachable through the expected port.

## 3. Five-Step Diagnostic Checklist

1. Check system resources using free -h and df -h.
2. Find the process using ps.
3. Check listening ports using ss -lntp.
4. Inspect application logs using tail.
5. Test the server using curl.

## 4. Log Locations

Application logs are stored in application-specific files.
System logs may be available using journalctl.

## 5. What I Learned

I learned how to monitor processes, check ports,
read logs and safely stop a web server.
## 6. System Journal

I used journalctl -n 5 --no-pager
to view the latest 5 system log entries.

Application logs are stored in server.log.
System service logs can be viewed using journalctl.
