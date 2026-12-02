# Linux CLI Reference: Networking Ssh Firewall


## ssh

> Secure Shell is a protocol used to securely log onto remote systems.
> It can be used for logging or executing commands on a remote server.
> More information: <https://man.openbsd.org/ssh>.

- Connect to a remote server:

`ssh {{username}}@{{remote_host}}`

- Connect to a remote server with a specific [i]dentity (private key):

`ssh {{username}}@{{remote_host}} -i {{path/to/key_file}}`

- Connect to a remote server with IP `10.0.0.1` and using a specific [p]ort (Note: `10.0.0.1` can be shortened to `10.1`):

`ssh {{username}}@10.0.0.1 -p {{2222}}`

- Run a command on a remote server with a [t]ty allocation allowing interaction with the remote command:

`ssh {{username}}@{{remote_host}} -t {{command}} {{command_arguments}}`

- SSH tunneling: Use [D]ynamic port forwarding (SOCKS proxy on `localhost:1080`):

`ssh {{username}}@{{remote_host}} -D 1080`

- SSH tunneling: Forward a specific port (`localhost:9999` to `example.org:80`) along with disabling pseudo-[T]ty allocation and executio[N] of remote commands:

`ssh {{username}}@{{remote_host}} -L 9999:example.org:80 -N -T`

- SSH [J]umping: Connect through a jumphost to a remote server (Multiple jump hops may be specified separated by comma characters):

`ssh {{username}}@{{remote_host}} -J {{username}}@{{jump_host}}`

- Close a hanged session:

`<Enter><~><.>`

## scp

> Secure copy.
> Copy files between hosts using Secure Copy Protocol over SSH.
> More information: <https://man.openbsd.org/scp>.

- Copy a local file to a remote host:

`scp {{path/to/local_file}} {{remote_host}}:{{path/to/remote_file}}`

- Use a specific port when connecting to the remote host:

`scp -P {{port}} {{path/to/local_file}} {{remote_host}}:{{path/to/remote_file}}`

- Copy a file from a remote host to a local directory:

`scp {{remote_host}}:{{path/to/remote_file}} {{path/to/local_directory}}`

- Recursively copy the contents of a directory from a remote host to a local directory:

`scp -r {{remote_host}}:{{path/to/remote_directory}} {{path/to/local_directory}}`

- Copy a file between two remote hosts transferring through the local host:

`scp -3 {{host1}}:{{path/to/remote_file}} {{host2}}:{{path/to/remote_directory}}`

- Use a specific username when connecting to the remote host:

`scp {{path/to/local_file}} {{remote_username}}@{{remote_host}}:{{path/to/remote_directory}}`

- Use a specific SSH private key for authentication with the remote host:

`scp -i {{~/.ssh/private_key}} {{path/to/local_file}} {{remote_host}}:{{path/to/remote_file}}`

- Use a specific proxy when connecting to the remote host:

`scp -J {{proxy_username}}@{{proxy_host}} {{path/to/local_file}} {{remote_host}}:{{path/to/remote_file}}`

## rsync

> Transfer files either to or from a remote host (but not between two remote hosts), by default using SSH.
> To specify a remote path, use `user@host:path/to/file_or_directory`.
> More information: <https://download.samba.org/pub/rsync/rsync.1>.

- Transfer a file (use `--dry-run` to simulate the transfer):

`rsync {{path/to/source}} {{path/to/destination}}`

- Use archive mode (recursively copy directories, copy symlinks without resolving, and preserve permissions, ownership, and modification times):

`rsync {{[-a|--archive]}} {{path/to/source}} {{path/to/destination}}`

- Compress the data as it is sent to the destination, display verbose and human-readable progress, and keep partially transferred files if interrupted:

`rsync {{[-zvhP|--compress --verbose --human-readable --partial --progress]}} {{path/to/source}} {{path/to/destination}}`

- Recursively copy directories and ensure each file is fully committed to disk rather than remaining in RAM:

`rsync {{[-r|--recursive]}} --fsync {{path/to/source}} {{path/to/destination}}`

- Transfer directory contents, but not the directory itself:

`rsync {{[-r|--recursive]}} {{path/to/source}}/ {{path/to/destination}}`

- Use archive mode, resolve symlinks, and skip files that are newer on the destination:

`rsync {{[-auL|--archive --update --copy-links]}} {{path/to/source}} {{path/to/destination}}`

- Transfer a directory from a remote host running `rsyncd` and delete files on the destination that do not exist on the source:

`rsync {{[-r|--recursive]}} --delete rsync://{{host}}/{{path/to/source}} {{path/to/destination}}`

- Transfer a file over SSH using a different port than the default (22) and show global progress:

`rsync {{[-e|--rsh]}} 'ssh -p {{port}}' --info progress2 {{host}}:{{path/to/source}} {{path/to/destination}}`

## ssh-keygen

> Generate SSH keys used for authentication, password-less logins, and other things.
> See also: `ssh-copy-id`.
> More information: <https://man.openbsd.org/ssh-keygen>.

- Generate a key interactively:

`ssh-keygen`

- Generate an ed25519 key with 32 key derivation function rounds and save the key to a specific file:

`ssh-keygen -f {{~/.ssh/filename}} -t ed25519 -a 32`

- Generate an RSA 4096-bit key with email as a comment:

`ssh-keygen -t rsa -b 4096 -C "{{comment|email}}"`

- Remove the keys of a host from the `known_hosts` file (useful when a known host has a new key):

`ssh-keygen -R {{remote_host}}`

- Retrieve the fingerprint of a key in MD5 Hex:

`ssh-keygen -f {{~/.ssh/filename}} -l -E md5`

- Change the password of a key:

`ssh-keygen -f {{~/.ssh/filename}} -p`

- Change the type of the key format (for example from OPENSSH format to PEM), the file will be rewritten in-place:

`ssh-keygen -f {{~/.ssh/OpenSSH_private_key}} -p -m PEM`

- Retrieve public key from private key:

`ssh-keygen -f {{~/.ssh/OpenSSH_private_key}} -y`

## ssh-copy-id

> Install your public key in a remote machine's authorized_keys.
> More information: <https://manned.org/ssh-copy-id>.

- Copy your keys to the remote machine:

`ssh-copy-id {{username}}@{{remote_host}}`

- Copy the given public key to the remote:

`ssh-copy-id -i {{path/to/certificate}} {{username}}@{{remote_host}}`

- Copy the given public key to the remote with specific port:

`ssh-copy-id -i {{path/to/certificate}} -p {{port}} {{username}}@{{remote_host}}`

## curl

> Transfer data from or to a server.
> Supports most protocols, including HTTP, HTTPS, FTP, SCP, etc.
> See also: `wcurl`, `wget`.
> More information: <https://curl.se/docs/manpage.html>.

- Make an HTTP GET request and dump the contents in `stdout`:

`curl {{https://example.com}}`

- Make an HTTP GET request, follow any `3xx` redirects, and dump the reply headers and contents to `stdout`:

`curl {{[-L|--location]}} {{[-D|--dump-header]}} - {{https://example.com}}`

- Download a file, saving the output under the filename indicated by the URL:

`curl {{[-O|--remote-name]}} {{https://example.com/filename.zip}}`

- Send form-encoded data (POST request of type `application/x-www-form-urlencoded`). Use `--data @file_name` or `--data @'-'` to read from `stdin`:

`curl {{[-X|--request]}} POST {{[-d|--data]}} '{{name=bob}}' {{http://example.com/form}}`

- Send a request with an extra header, using a custom HTTP method and over a proxy (such as BurpSuite), ignoring insecure self-signed certificates:

`curl {{[-k|--insecure]}} {{[-x|--proxy]}} {{http://127.0.0.1:8080}} {{[-H|--header]}} '{{Authorization: Bearer token}}' {{[-X|--request]}} {{GET|PUT|POST|DELETE|PATCH|...}} {{https://example.com}}`

- Send data in JSON format, specifying the appropriate Content-Type header:

`curl {{[-d|--data]}} '{{{"name":"bob"}}}' {{[-H|--header]}} '{{Content-Type: application/json}}' {{http://example.com/users/1234}}`

- Pass client certificate and private key for the request, skipping certificate validation:

`curl {{[-E|--cert]}} {{client.pem}} --key {{key.pem}} {{[-k|--insecure]}} {{https://example.com}}`

- Resolve a hostname to a custom IP address, with verbose output (similar to editing the `/etc/hosts` file for custom DNS resolution):

`curl {{[-v|--verbose]}} --resolve {{example.com}}:{{80}}:{{127.0.0.1}} {{http://example.com}}`

## wget

> Download files from the Web.
> Supports HTTP, HTTPS, and FTP.
> See also: `wcurl`, `curl`.
> More information: <https://www.gnu.org/software/wget/manual/wget.html>.

- Download the contents of a URL to a file (named "foo" in this case):

`wget {{https://example.com/foo}}`

- Download the contents of a URL to a specific file:

`wget {{[-O|--output-document]}} {{path/to/file}} {{https://example.com/foo}}`

- Download a single web page and all its resources with 3-second intervals between requests (scripts, stylesheets, images, etc.):

`wget {{[-pkw|--page-requisites --convert-links --wait]}} 3 {{https://example.com/some_page.html}}`

- Download all listed files within a directory and its sub-directories (does not download embedded page elements):

`wget {{[-mnp|--mirror --no-parent]}} {{https://example.com/some_path/}}`

- Limit the download speed and the number of connection retries:

`wget --limit-rate {{300k}} {{[-t|--tries]}} {{100}} {{https://example.com/some_path/}}`

- Download a file from an HTTP server using Basic Auth (also works for FTP):

`wget --user {{username}} --password {{password}} {{https://example.com}}`

- Continue an incomplete download:

`wget {{[-c|--continue]}} {{https://example.com}}`

- Download all URLs stored in a text file to a specific directory:

`wget {{[-P|--directory-prefix]}} {{path/to/directory}} {{[-i|--input-file]}} {{path/to/URLs.txt}}`

## ss

> Utility to investigate sockets.
> More information: <https://manned.org/ss>.

- Show all TCP/UDP/RAW/UNIX sockets:

`ss {{[-a|--all]}} {{--tcp|--udp|--raw|--unix}}`

- Filter TCP sockets by states, only/exclude:

`ss {{state|exclude}} {{bucket|big|connected|synchronized|...}}`

- Show all TCP sockets connected to the local HTTPS port (443):

`ss {{[-t|--tcp]}} src :443`

- Show all TCP sockets listening on the local 8080 port:

`ss {{[-lt|--listening --tcp]}} src :8080`

- Show all TCP sockets along with processes connected to a remote SSH port:

`ss {{[-pt|--processes --tcp]}} dst :ssh`

- Show all UDP sockets connected on specific source and destination ports:

`ss {{[-u|--udp]}} 'sport == :{{source_port}} and dport == :{{destination_port}}'`

- Show all TCP IPv4 sockets locally connected on the subnet 192.168.0.0/16:

`ss {{[-4t|--ipv4 --tcp]}} src 192.168/16`

- Kill IPv4 or IPv6 Socket Connection with a specific destination IP and port:

`ss {{[-K|--kill]}} dst {{ip_address}} dport = {{port}}`

## netstat

> Display network-related information such as open connections, open socket ports, etc.
> See also: `ss`.
> More information: <https://manned.org/netstat>.

- List all ports:

`netstat {{[-a|--all]}}`

- List all listening ports:

`netstat {{[-l|--listening]}}`

- List listening TCP ports:

`netstat {{[-t|--tcp]}}`

- Display PID and program names:

`netstat {{[-p|--program]}}`

- List information continuously:

`netstat {{[-c|--continuous]}}`

- List routes and do not resolve IP addresses to hostnames:

`netstat {{[-rn|--route --numeric]}}`

- List listening TCP and UDP ports (+ user and process if you're root):

`netstat {{[-tulpne|--tcp --udp --listening --program --numeric --extend]}}`

## lsof

> List open files and the corresponding processes.
> Note: Root privileges are required to list files opened by others.
> More information: <https://manned.org/lsof>.

- Find the processes that have a given file open:

`lsof {{path/to/file}}`

- Find the process that opened a local internet port:

`lsof -i :{{port}}`

- Only output the process ID (PID):

`lsof -t {{path/to/file}}`

- List files opened by the given user:

`lsof -u {{username}}`

- List files opened by the given command or process:

`lsof -c {{process_or_command_name}}`

- List files opened by a specific process, given its PID:

`lsof -p {{process_id}}`

- List open files in a directory:

`lsof +D {{path/to/directory}}`

- Find the process that is listening on a local IPv6 TCP port and don't convert network or port numbers:

`lsof -i6TCP:{{port}} -sTCP:LISTEN -n -P`

## ip

> Show/manipulate routing, devices, policy routing, and tunnels.
> Some subcommands such as `address` have their own usage documentation.
> More information: <https://manned.org/ip.8>.

- List interfaces with detailed info:

`ip {{[a|address]}}`

- List interfaces with brief network layer info:

`ip {{[-br|-brief]}} {{[a|address]}}`

- List interfaces with brief link layer info:

`ip {{[-br|-brief]}} {{[l|link]}}`

- Display the routing table:

`ip {{[r|route]}}`

- Show neighbors (ARP table):

`ip {{[n|neighbor]}}`

- Make an interface up/down:

`sudo ip {{[l|link]}} {{[s|set]}} {{ethX}} {{up|down}}`

- Add/Delete an IP address to an interface:

`sudo ip {{[a|address]}} {{add|delete}} {{ip_address}}/{{mask}} dev {{ethX}}`

- Add a default route:

`sudo ip {{[r|route]}} {{[a|add]}} default via {{ip_address}} dev {{ethX}}`

## ping

> Send ICMP ECHO_REQUEST packets to network hosts.
> See also: `mtr`.
> More information: <https://manned.org/ping>.

- Ping a host with IP `10.0.0.1` (Note: `10.0.0.1` can be shortened to `10.1`):

`ping 10.0.0.1`

- Ping a host only a specific number of times:

`ping -c {{count}} {{host}}`

- Ping host, specifying the interval in seconds between requests (default is 1 second):

`ping -i {{seconds}} {{host}}`

- Ping host without trying to look up symbolic names for addresses:

`ping -n {{host}}`

- Ping host and ring the bell when a packet is received (if your terminal supports it):

`ping -a {{host}}`

- Also display a message if no response was received:

`ping -O {{host}}`

- Ping a host with specific [c]ount of pings, per-packet time to [W]ait for a response, and total [w]ait time limit of the entire ping run:

`ping -c {{count}} -W {{seconds}} -w {{seconds}} {{host}}`

- Ping all IPv6 local network hosts:

`ping -6 ff02::1%{{eth0}}`

## traceroute

> Print the route packets trace to network host.
> See also: `mtr`.
> More information: <https://manned.org/traceroute>.

- Traceroute to a host:

`traceroute {{example.com}}`

- Disable IP address and host name mapping:

`traceroute -n {{example.com}}`

- Specify wait time in seconds for response:

`traceroute {{[-w|--wait]}} {{0.5}} {{example.com}}`

- Specify number of queries per hop:

`traceroute {{[-q|--queries]}} {{5}} {{example.com}}`

- Specify size in bytes of probing packet:

`traceroute {{example.com}} {{42}}`

- Determine the MTU to the destination:

`traceroute --mtu {{example.com}}`

- Use ICMP instead of UDP for tracerouting:

`traceroute {{[-I|--icmp]}} {{example.com}}`

## dig

> DNS lookup utility.
> See also: `resolvectl`, `nslookup`, `host`.
> More information: <https://manned.org/dig>.

- Look up the IP(s) associated with a hostname (A records):

`dig +short {{example.com}}`

- Get a detailed answer for a given domain (A records):

`dig +noall +answer {{example.com}}`

- Query a specific DNS record type associated with a given domain name:

`dig +short {{example.com}} {{A|MX|TXT|CNAME|NS}}`

- Specify an alternate DNS server to query and optionally use DNS over TLS (DoT):

`dig {{+tls}} @{{1.1.1.1|8.8.8.8|9.9.9.9|...}} {{example.com}}`

- Perform a reverse DNS lookup on an IP address (PTR record):

`dig -x {{8.8.8.8}}`

- Find authoritative name servers for the zone and display SOA records:

`dig +nssearch {{example.com}}`

- Perform iterative queries and display the entire trace path to resolve a domain name:

`dig +trace {{example.com}}`

- Query a DNS server over a non-standard [p]ort using the TCP protocol:

`dig +tcp -p {{port}} @{{dns_server_ip}} {{example.com}}`

## nslookup

> Query name servers for various domain records.
> See also: `dig`, `resolvectl`, `host`.
> More information: <https://manned.org/nslookup>.

- Query your system's default name server for an IP address (A record) of the domain:

`nslookup {{example.com}}`

- Query a given name server for an NS record of the domain:

`nslookup -type=NS {{example.com}} {{8.8.8.8}}`

- Query for a reverse lookup (PTR record) of an IP address:

`nslookup -type=PTR {{54.240.162.118}}`

- Query for ANY available records using TCP protocol:

`nslookup -vc -type=ANY {{example.com}}`

- Query a given name server for the whole zone file (zone transfer) of the domain using TCP protocol:

`nslookup -vc -type=AXFR {{example.com}} {{name_server}}`

- Query for a mail server (MX record) of the domain, showing details of the transaction:

`nslookup -type=MX -debug {{example.com}}`

- Query a given name server on a specific port number for a TXT record of the domain:

`nslookup -port={{port_number}} -type=TXT {{example.com}} {{name_server}}`

## ufw

> Uncomplicated Firewall.
> Frontend for `iptables` aiming to make configuration of a firewall easier.
> Some subcommands such as `allow`, `enable`, `delete`, etc. have their own usage documentation.
> More information: <https://manned.org/ufw>.

- Enable/Disable `ufw`:

`sudo ufw {{enable|disable}}`

- Show `ufw` rules, along with their numbers:

`sudo ufw status numbered`

- Allow incoming traffic on port 5432 on this host with a comment identifying the service:

`sudo ufw allow 5432 comment "{{Service}}"`

- Allow only TCP traffic from 192.168.0.4 to any address on this host, on port 22:

`sudo ufw allow proto tcp from 192.168.0.4 to any port 22`

- Allow traffic from any IP on the 192.168.0/24 subnet on this host, through port 53, only on the eth0 interface:

`sudo ufw allow in on eth0 from 192.168.0.0/24 to any port 53`

- Deny traffic on port 80 on this host:

`sudo ufw deny 80`

- Deny all UDP traffic to ports in range 8412:8500:

`sudo ufw deny proto udp from any to any port 8412:8500`

- Delete a particular rule. The rule number can be retrieved from the `ufw status numbered` command:

`sudo ufw delete {{rule_number}}`

## iptables

> Configure tables, chains, and rules of the Linux kernel IPv4 firewall.
> Use `ip6tables` to set rules for IPv6 traffic.
> See also: `iptables-save`, `iptables-restore`.
> More information: <https://manned.org/iptables>.

- View chains, rules, packet/byte counters, and line numbers for the filter table:

`sudo iptables {{[-vnL --line-numbers|--verbose --numeric --list --line-numbers]}}`

- Set chain policy rule:

`sudo iptables {{[-P|--policy]}} {{chain}} {{rule}}`

- Append rule to chain policy for IP:

`sudo iptables {{[-A|--append]}} {{chain}} {{[-s|--source]}} {{ip_address}} {{[-j|--jump]}} {{rule}}`

- Append rule to chain policy for IP considering protocol and port:

`sudo iptables {{[-A|--append]}} {{chain}} {{[-s|--source]}} {{ip_address}} {{[-p|--protocol]}} {{tcp|udp|icmp|...}} --dport {{port}} {{[-j|--jump]}} {{rule}}`

- Add a NAT rule to translate all traffic from the `192.168.0.0/24` subnet to the host's public IP:

`sudo iptables {{[-t|--table]}} {{nat}} {{[-A|--append]}} {{POSTROUTING}} {{[-s|--source]}} {{192.168.0.0/24}} {{[-j|--jump]}} {{MASQUERADE}}`

- Delete chain rule:

`sudo iptables {{[-D|--delete]}} {{chain}} {{rule_line_number}}`

## nc

> Redirect I/O into a network stream through this versatile tool.
> More information: <https://manned.org/nc>.

- Start a [l]istener on the specified TCP [p]ort and send a file into it:

`nc <{{filename}} -l -p {{port}}`

- Connect to a target listener on the specified port and receive a file from it:

`nc {{host}} {{port}} >{{received_filename}}`

- Scan the open TCP ports of a specified host:

`nc -v -z -w {{timeout_in_seconds}} {{host}} {{start_port}}-{{end_port}}`

- Start a [l]istener on the specified TCP [p]ort and provide your local shell access to the connected party (this is dangerous and can be abused):

`nc -l -p {{port}} -e {{shell_executable}}`

- Connect to a target listener and provide your local shell access to the remote party (this is dangerous and can be abused):

`nc {{host}} {{port}} -e {{shell_executable}}`

- Act as a proxy and forward data from a local TCP port to the given remote host:

`nc -l -p {{local_port}} | nc {{host}} {{remote_port}}`

- Send an HTTP GET request:

`echo -e "GET / HTTP/1.1\nHost: {{host}}\n\n" | nc {{host}} 80`

## telnet

> Connect to a specified port of a host using the telnet protocol.
> More information: <https://manned.org/telnet>.

- Telnet to the default port of a host:

`telnet {{host}}`

- Telnet to a specific port of a host:

`telnet {{ip_address}} {{port}}`

- [Interactive] Exit a telnet session:

`quit`

- Emit the default escape character combination for terminating the session:

`<Ctrl ]>`

- Start `telnet` with "x" as the session termination character:

`telnet {{[-e|--escape]}} {{x}} {{ip_address}} {{port}}`

- Telnet to Star Wars animation:

`telnet {{towel.blinkenlights.nl}}`

## openssl

> OpenSSL cryptographic toolkit.
> Some subcommands such as `req` have their own usage documentation.
> More information: <https://docs.openssl.org/master/man1/openssl/>.

- Generate a private key and encrypt the output file using AES-256:

`openssl genpkey -algorithm {{rsa|ed25519|...}} -out {{path/to/private.key}} -aes256`

- Generate the corresponding public key from the private key `private.key` using `rsa`:

`openssl rsa -in {{path/to/private.key}} -pubout -out {{path/to/public.key}}`

- Generate a self-signed certificate valid for a specified number of days (365):

`openssl req -new -x509 -key {{path/to/private.key}} -out {{path/to/certificate.crt}} -days 365`

- Convert a certificate to `.pem` or `.der` format:

`openssl x509 -in {{path/to/certificate.crt}} -out {{path/to/certificate}}.{{pem|der}} -outform {{pem|der}}`

- Check certificate details:

`openssl x509 -in {{path/to/certificate.crt}} -text -noout`

- Generate a certificate signing request (CSR):

`openssl req -new -key {{path/to/private.key}} -out {{path/to/request.csr}}`

- Display help:

`openssl help`

- Display version:

`openssl version`

## certbot

> The Let's Encrypt Agent for automatically obtaining and renewing TLS certificates.
> Successor to `letsencrypt`.
> More information: <https://eff-certbot.readthedocs.io/en/latest/using.html>.

- Obtain a new certificate via webroot authorization, but do not install it automatically:

`sudo certbot certonly --webroot {{[-w|--webroot-path]}} {{path/to/webroot}} {{[-d|--domain]}} {{subdomain.example.com}}`

- Obtain a new certificate via `nginx` authorization, installing the new certificate automatically:

`sudo certbot --nginx {{[-d|--domain]}} {{subdomain.example.com}}`

- Obtain a new certificate via apache authorization, installing the new certificate automatically:

`sudo certbot --apache {{[-d|--domain]}} {{subdomain.example.com}}`

- Renew all Let's Encrypt certificates that expire in 30 days or less (don't forget to restart any servers that use them afterwards):

`sudo certbot renew`

- Simulate the obtaining of a new certificate without actually saving any new certificates to disk:

`sudo certbot --webroot {{[-w|--webroot-path]}} {{path/to/webroot}} {{[-d|--domain]}} {{subdomain.example.com}} --dry-run`

- Obtain an untrusted test certificate instead:

`sudo certbot --webroot {{[-w|--webroot-path]}} {{path/to/webroot}} {{[-d|--domain]}} {{subdomain.example.com}} --test-cert`
