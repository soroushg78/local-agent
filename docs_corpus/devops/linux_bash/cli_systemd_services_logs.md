# Linux CLI Reference: Systemd Services Logs


## systemctl

> Control the systemd system and service manager.
> Some subcommands such as `disable`, `status`, `reboot`, etc. have their own usage documentation.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/systemctl.html>.

- Show all running services:

`systemctl status`

- List failed units:

`systemctl --failed`

- Start/Stop/Restart/Reload/Show the status of a service:

`systemctl {{start|stop|restart|reload|status}} {{unit}}`

- Enable/Disable a unit to be started on bootup:

`systemctl {{enable|disable}} {{unit}}`

- Reload systemd, scan for new or changed units:

`systemctl daemon-reload`

- Check if a unit is active/enabled/failed:

`systemctl {{is-active|is-enabled|is-failed}} {{unit}}`

- List all service/socket/automount units filtering by running/failed state:

`systemctl list-units {{[-t|--type]}} {{service|socket|automount|...}} --state {{failed|running}}`

- Show the contents & absolute path of a unit file or edit it:

`systemctl {{cat|edit}} {{unit}}`

## journalctl

> Query the systemd journal.
> See also: `dmesg`.
> More information: <https://www.freedesktop.org/software/systemd/man/latest/journalctl.html>.

- Show the latest `n` lines and follow new messages (like `tail --follow` for traditional syslog):

`journalctl {{[-n|--lines]}} {{n}} {{[-f|--follow]}}`

- Show all messages with priority level 3 (errors) from the boot before last shutdown:

`journalctl {{[-b|--boot]}} -1 {{[-p|--priority]}} 3`

- Show all messages by a specific unit:

`journalctl {{[-u|--unit]}} {{unit}}`

- Show logs for a given unit since the last time it started:

`journalctl _SYSTEMD_INVOCATION_ID=$(systemctl show --value --property=InvocationID {{unit}})`

- Filter messages within a time range (either timestamp or placeholders like "yesterday"):

`journalctl {{[-S|--since]}} {{now|today|yesterday|tomorrow|...}} {{[-U|--until]}} "{{YYYY-MM-DD HH:MM:SS}}"`

- Show all messages by a specific process:

`journalctl _PID={{process_id}}`

- Show all messages by a specific executable:

`journalctl {{path/to/executable}}`

- Delete journal logs which are older than 2 days:

`journalctl --vacuum-time 2d`

## service

> Manage services by running init scripts.
> The full script path should be omitted (`/etc/init.d/` is assumed).
> More information: <https://manned.org/service>.

- List the name and status of all services:

`service --status-all`

- Start/Stop/Restart/Reload service (start/stop should always be available):

`service {{service_name}} {{start|stop|restart|reload}}`

- Do a full restart (runs script twice with start and stop):

`service {{service_name}} --full-restart`

- Show the current status of a service:

`service {{service_name}} status`

## ps

> Information about running processes.
> More information: <https://manned.org/ps>.

- List all running processes:

`ps aux`

- List all running processes including the full command string:

`ps auxww`

- Search for a process that matches a string (the brackets will prevent `grep` from matching itself):

`ps aux | grep {{[s]tring}}`

- List all processes of the current user in extra full format:

`ps {{[-u|--user]}} $(id {{[-u|--user]}}) -F`

- List all processes of the current user as a tree:

`ps {{[-u|--user]}} $(id {{[-u|--user]}}) f`

- Get the parent PID of a process:

`ps {{[-o|--format]}} ppid= {{[-p|--pid]}} {{process_id}}`

- Sort processes by memory consumption:

`ps {{[k|--sort]}} size`

- Display threads for a specific process:

`ps -L {{[-p|--pid]}} {{process_id}}`

## top

> Display dynamic real-time information about running processes.
> See also: `htop`, `atop`, `glances`, `btop`, `btm`.
> More information: <https://manned.org/top>.

- Start `top`:

`top`

- Do not show any idle or zombie processes:

`top {{[-i|--idle-toggle]}}`

- Show only processes owned by given user:

`top {{[-u|--filter-only-euser]}} {{username}}`

- Sort processes by a field:

`top {{[-o|--sort-override]}} {{field_name}}`

- Show the individual threads of a given process:

`top {{[-Hp|--threads-show --pid]}} {{process_id}}`

- Show only the processes with the given PID(s), passed as a comma-separated list. (Normally you wouldn't know PIDs off hand. This example picks the PIDs from the process name):

`top {{[-p|--pid]}} $(pgrep {{[-d|--delimiter]}} ',' {{process_name}})`

- Display help about interactive commands:

`<?>`

## htop

> Display dynamic real-time information about running processes.
> An enhanced version of `top`.
> See also: `top`, `atop`, `glances`, `btop`, `btm`.
> More information: <https://manned.org/htop>.

- Start `htop`:

`htop`

- Start `htop` displaying processes owned by a specific user:

`htop {{[-u|--user]}} {{username}}`

- Display processes hierarchically in a tree view to show the parent-child relationships:

`htop {{[-t|--tree]}}`

- Sort processes by a specified `sort_item` (use `htop --sort help` for available options):

`htop {{[-s|--sort]}} {{sort_item}}`

- Start `htop` with the specified delay between updates, in tenths of a second (i.e. 50 = 5 seconds):

`htop {{[-d|--delay]}} {{50}}`

- Disable all system and process changing features:

`htop --readonly`

- See interactive commands while running `htop`:

`{{<F1>|<?>}}`

- Switch to a different tab:

`<Tab>`

## kill

> Send a signal to a process, usually related to stopping the process.
> All signals except for `SIGKILL` and `SIGSTOP` can be intercepted by the process to perform a clean exit.
> More information: <https://manned.org/kill>.

- Terminate a program using the default `SIGTERM` (terminate) signal:

`kill {{process_id}}`

- List signal values and their corresponding names (to be used without the `SIG` prefix). The available options may depend on the `kill` implementation:

`kill {{-l|-L|--table}}`

- Terminate a background job:

`kill %{{job_id}}`

- Terminate a program using the `SIGHUP` (hang up) signal. Many daemons will reload instead of terminating:

`kill {{[-1|-SIGHUP]}} {{process_id}}`

- Terminate a program using the `SIGINT` (interrupt) signal. This is typically initiated by the user pressing `<Ctrl c>`:

`kill {{[-2|-SIGINT]}} {{process_id}}`

- Signal the operating system to immediately terminate a program (which gets no chance to capture the signal):

`kill {{[-9|-SIGKILL]}} {{process_id}}`

- Signal the operating system to pause a program until a `SIGCONT` ("continue") signal is received:

`kill {{[-19|-SIGSTOP]}} {{process_id}}`

- Send a `SIGUSR1` signal to all processes with the given GID (group id):

`kill {{[-10|-SIGUSR1]}} -{{group_id}}`

## killall

> Send kill signal to all instances of a process by name (must be exact name).
> All signals except `SIGKILL` and `SIGSTOP` can be intercepted by the process, allowing a clean exit.
> More information: <https://manned.org/killall>.

- Terminate a process using the default `SIGTERM` (terminate) signal:

`killall {{process_name}}`

- List available signal names (to be used without the `SIG` prefix):

`killall {{[-l|--list]}}`

- Interactively ask for confirmation before termination:

`killall {{[-i|--interactive]}} {{process_name}}`

- Terminate a process using the `SIGINT` (interrupt) signal, which is the same signal sent by pressing `<Ctrl c>`:

`killall {{[-2|-SIGINT]}} {{process_name}}`

- Force kill a process:

`killall {{[-9|-SIGKILL]}} {{process_name}}`

## pkill

> Signal process by name.
> Mostly used for stopping processes.
> More information: <https://manned.org/pkill>.

- Kill all processes which match:

`pkill "{{process_name}}"`

- Kill all processes which match their full command instead of just the process name:

`pkill {{[-f|--full]}} "{{command_name}}"`

- Force kill matching processes (can't be blocked):

`pkill {{[-9|-SIGKILL]}} "{{process_name}}"`

- Send `SIGUSR1` signal to processes which match:

`pkill {{[-USR1|-SIGUSR1]}} "{{process_name}}"`

- Kill the main `firefox` process to close the browser:

`pkill {{[-o|--oldest]}} "{{firefox}}"`

## pgrep

> Find or signal processes by name.
> See also: `pidof`.
> More information: <https://manned.org/pgrep>.

- Return PIDs of any running processes with a matching command string:

`pgrep {{process_name}}`

- Also display the full command:

`pgrep {{[-a|--list-full]}} {{process_name}}`

- Search for processes including their command-line options:

`pgrep {{[-f|--full]}} "{{process_name}} {{parameter}}"`

- Search for processes run by a specific user:

`pgrep {{[-u|--euid]}} {{username}} {{process_name}}`

## nohup

> Allow for a process to live when the terminal gets killed.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/nohup-invocation.html>.

- Run a process that can live beyond the terminal:

`nohup {{command}} {{argument1 argument2 ...}}`

- Launch `nohup` in background mode:

`nohup {{command}} {{argument1 argument2 ...}} &`

- Run a shell script that can live beyond the terminal:

`nohup {{path/to/script.sh}} &`

- Run a process and write the output to a specific file:

`nohup {{command}} {{argument1 argument2 ...}} >{{path/to/output_file}} &`

## cron

> A system scheduler for running jobs or tasks unattended.
> The command to submit, edit, or delete entries to `cron` is called `crontab`.
> More information: <https://manned.org/cron>.

- View documentation for managing `cron` entries:

`tldr crontab`

## crontab

> Schedule cron jobs to run on a time interval for the current user.
> More information: <https://manned.org/crontab>.

- [e]dit the crontab file for the current user:

`crontab -e`

- [e]dit the crontab file for a specific [u]ser:

`sudo crontab -e -u {{user}}`

- Replace the current crontab with the contents of the given file:

`crontab {{path/to/file}}`

- [l]ist existing cron jobs for the current user:

`crontab -l`

- [r]emove all cron jobs for the current user:

`crontab -r`

- Sample cron job which runs at 10:00 every day (* means any value):

`0 10 * * * {{command_to_execute}}`

- Sample cron job which runs a command every 10 minutes:

`*/10 * * * * {{command_to_execute}}`

- Sample cron job which runs a certain script at 02:30 every Friday:

`30 2 * * Fri /{{path/to/script.sh}}`

## at

> Execute commands once at a later time.
> Results will be sent to the users mail.
> More information: <https://manned.org/at>.

- Start the `atd` daemon:

`systemctl start atd`

- Create commands interactively and execute them in 5 minutes (press `<Ctrl d>` when done):

`at now + 5 minutes`

- Create commands interactively and execute them at a specific time:

`at {{hh:mm}}`

- Execute a command from `stdin` at 10:00 AM today:

`echo "{{command}}" | at 1000`

- Execute commands from a given file next Tuesday:

`at -f {{path/to/file}} 9:30 PM Tue`

- List all queued jobs for the current user (same as `atq`):

`at -l`

- View a specified job:

`at -c {{job_number}}`

## uptime

> Tell how long the system has been running and other information.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/uptime-invocation.html>.

- Print current time, uptime, number of logged-in users, and other information:

`uptime`

- Show only the amount of time the system has been booted for:

`uptime {{[-p|--pretty]}}`

- Print the date and time the system booted up at:

`uptime {{[-s|--since]}}`

- Display the time data in seconds:

`uptime {{[-r|--raw]}}`

- Display version:

`uptime {{[-V|--version]}}`

## free

> Display amount of free and used memory in the system.
> More information: <https://manned.org/free>.

- Display system memory in KiB:

`free`

- Display memory in bytes/KiB/MiB/GiB (power of 1024):

`free -{{b|k|m|g}}`

- Display memory in the most appropriate human-readable units (KiB/MiB/GiB etc):

`free {{[-h|--human]}}`

- Display memory in the most appropriate human-readable unit that is a power of 1000 (kB/MB/GB etc):

`free {{-h|--human}} --si`

- Refresh the output every 2 seconds:

`free {{[-s|--seconds]}} 2`

## vmstat

> Report information about processes, memory, paging, block IO, traps, disks, and CPU activity.
> More information: <https://manned.org/vmstat>.

- Display virtual memory statistics:

`vmstat`

- Display reports every 2 seconds for 5 times:

`vmstat 2 5`
