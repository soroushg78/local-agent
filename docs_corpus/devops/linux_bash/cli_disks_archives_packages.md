# Linux CLI Reference: Disks Archives Packages


## df

> Display an overview of the filesystem disk space usage.
> See also: `ncdu`, `duf`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/df-invocation.html>.

- Display all filesystems and their disk usage:

`df`

- Display all filesystems in human-readable form:

`df {{[-h|--human-readable]}}`

- Display the filesystem containing the specified file or directory:

`df {{path/to/file_or_directory}}`

- Include statistics on the number of free inodes:

`df {{[-i|--inodes]}}`

- Display filesystems but exclude the specified types:

`df {{[-x|--exclude-type]}} {{squashfs}} {{[-x|--exclude-type]}} {{tmpfs}}`

- Display filesystem types:

`df {{[-T|--print-type]}}`

## du

> Disk usage: estimate and summarize file and directory space usage.
> See also: `ncdu`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/du-invocation.html>.

- List the sizes of a directory and any subdirectories, in the given unit (B/KiB/MiB):

`du -{{b|k|m}} {{path/to/directory}}`

- List the sizes of a directory and any subdirectories, in human-readable form (i.e. auto-selecting the appropriate unit for each size):

`du {{[-h|--human-readable]}} {{path/to/directory}}`

- Show the size of a single directory, in human-readable units:

`du {{[-sh|--summarize --human-readable]}} {{path/to/directory}}`

- List the human-readable sizes of a directory and of all the files and directories within it:

`du {{[-ah|--all --human-readable]}} {{path/to/directory}}`

- List the human-readable sizes of a directory and any subdirectories, up to `n` levels deep:

`du {{[-h|--human-readable]}} {{[-d|--max-depth]}} {{n}} {{path/to/directory}}`

- List the human-readable size of all `.jpg` files in current directory, and show a cumulative total at the end:

`du {{[-ch|--total --human-readable]}} *.jpg`

- List all files and directories (including hidden ones) above a certain threshold size (useful for investigating what is actually taking up the space):

`du {{[-ah|--all --human-readable]}} {{[-t|--threshold]}} {{1G|1024M|1048576K}} .[^.]* *`

## lsblk

> List information about devices.
> More information: <https://manned.org/lsblk>.

- List all storage devices in a tree-like format:

`lsblk`

- Also list empty devices:

`lsblk {{[-a|--all]}}`

- Print the SIZE column in bytes rather than in a human-readable format:

`lsblk {{[-b|--bytes]}}`

- Output info about filesystems:

`lsblk {{[-f|--fs]}}`

- Use ASCII characters for tree formatting:

`lsblk {{[-i|--ascii]}}`

- Output info about block-device topology:

`lsblk {{[-t|--topology]}}`

- Exclude the devices specified by the comma-separated list of major device numbers:

`lsblk {{[-e|--exclude]}} {{1,7,...}}`

- Add extra information to the output using a comma-separated list of columns (omit the `+` sign to only display the specified columns):

`lsblk {{[-o|--output]}} +{{NAME,ROTA,SERIAL,MODEL,TRAN,TYPE,SIZE,FSTYPE,MOUNTPOINT,...}}`

## mount

> Get access to an entire filesystem in one directory.
> See also: `udisksctl`.
> More information: <https://manned.org/mount.8>.

- Show all mounted filesystems:

`mount`

- Mount a device to a directory:

`mount {{path/to/device_file}} {{path/to/target_directory}}`

- Create a specific directory if it does not exist and mount a device to it:

`mount {{[-m|--mkdir]}} {{path/to/device_file}} {{path/to/target_directory}}`

- Mount a device to a directory for a specific user:

`mount {{[-o|--options]}} uid={{user_id}},gid={{group_id}} {{path/to/device_file}} {{path/to/target_directory}}`

- Mount a CD-ROM device (with the filetype ISO9660) to `/cdrom` (readonly):

`mount {{[-t|--types]}} iso9660 {{[-o|--options]}} ro {{/dev/cdrom}} /cdrom`

- Mount all the filesystems defined in `/etc/fstab`:

`mount {{[-a|--all]}}`

- Mount a specific filesystem described in `/etc/fstab` (e.g. `/dev/sda1 /path/to/mount_point ext2 defaults 0 2`):

`mount {{path/to/mount_point}}`

- Mount a directory to another directory:

`mount {{[-B|--bind]}} {{path/to/old_directory}} {{path/to/new_directory}}`

## umount

> Unlink a filesystem from its mount point, making it no longer accessible.
> A filesystem cannot be unmounted when it is busy.
> More information: <https://manned.org/umount.8>.

- Unmount a filesystem, by passing the path to the source it is mounted from:

`sudo umount {{path/to/device_file}}`

- Unmount a filesystem, by passing the path to the target where it is mounted:

`sudo umount {{path/to/mounted_directory}}`

- When an unmount fails, try to remount the filesystem read-only:

`sudo umount {{[-r|--read-only]}} {{path/to/mounted_directory}}`

- Recursively unmount each specified directory:

`sudo umount {{[-R|--recursive]}} {{path/to/mounted_directory}}`

- Unmount all mounted filesystems (except the `proc` filesystem):

`sudo umount {{[-a|--all]}}`

- Detach a filesystem from the filesystem hierarchy and unmount it as soon as there are no references to it:

`sudo umount {{[-l|--lazy]}} {{path/to/mounted_directory}}`

## fdisk

> Manage partition tables and partitions on a storage drive.
> See also: `partprobe`, `parted`, `cfdisk`.
> More information: <https://manned.org/fdisk>.

- List partitions:

`sudo fdisk {{[-l|--list]}}`

- Start the interactive partition manipulator:

`sudo fdisk {{/dev/sdX}}`

- Open a help [m]enu:

`<m>`

- View the [p]artition table:

`<p>`

- Create a [n]ew partition:

`<n>`

- Select a partition to [d]elete:

`<d>`

- [w]rite the changes made:

`<w>`

- Discard the changes made and [q]uit:

`<q>`

## tar

> Archiving utility.
> Often combined with a compression method, such as `gzip` or `bzip2`.
> More information: <https://www.gnu.org/software/tar/manual/tar.html>.

- [c]reate an archive and write it to a [f]ile:

`tar cf {{path/to/target.tar}} {{path/to/file1 path/to/file2 ...}}`

- [c]reate a g[z]ipped archive and write it to a [f]ile:

`tar czf {{path/to/target.tar.gz}} {{path/to/file1 path/to/file2 ...}}`

- [c]reate a g[z]ipped (compressed) archive from a directory using relative paths:

`tar czf {{path/to/target.tar.gz}} {{[-C|--directory]}} {{path/to/directory}} .`

- E[x]tract a (compressed) archive [f]ile into the current directory [v]erbosely:

`tar xvf {{path/to/source.tar.ext}}`

- E[x]tract a (compressed) archive [f]ile into the target directory:

`tar xf {{path/to/source.tar.ext}} {{[-C|--directory]}} {{path/to/directory}}`

- [c]reate a compressed archive and write it to a [f]ile, using the file extension to [a]utomatically determine the compression program:

`tar caf {{path/to/target.tar.xz}} {{path/to/file1 path/to/file2 ...}}`

- Lis[t] the contents of a tar [f]ile [v]erbosely:

`tar tvf {{path/to/source.tar}}`

- E[x]tract files matching a pattern from an archive [f]ile:

`tar xf {{path/to/source.tar}} --wildcards "{{*.html}}"`

## gzip

> Compress/uncompress files with `gzip` compression (LZ77).
> More information: <https://www.gnu.org/software/gzip/manual/gzip.html>.

- Compress a file, replacing it with a `gzip` archive:

`gzip {{path/to/file}}`

- Decompress a file, replacing it with the original uncompressed version:

`gzip {{[-d|--decompress]}} {{path/to/file.gz}}`

- Display the name and reduction percentage for each file compressed:

`gzip {{[-v|--verbose]}} {{path/to/file}}`

- Compress a file, keeping the original file:

`gzip {{[-k|--keep]}} {{path/to/file}}`

- Compress a file, specifying the output filename:

`gzip {{[-c|--stdout]}} {{path/to/file}} >{{path/to/compressed_file.gz}}`

- Decompress a `gzip` archive specifying the output filename:

`gzip {{[-cd|--stdout --decompress]}} {{path/to/file.gz}} >{{path/to/uncompressed_file}}`

- Specify the compression level. 1 is the fastest (low compression), 9 is the slowest (high compression), 6 is the default:

`gzip -{{1..9}} {{[-c|--stdout]}} {{path/to/file}} >{{path/to/compressed_file.gz}}`

- List the contents of a compressed file:

`gzip {{[-l|--list]}} {{path/to/file.txt.gz}}`

## gunzip

> This command is an alias of `gzip --decompress`.

- View documentation for the original command:

`tldr gzip`

## zip

> Package and compress (archive) files into a Zip archive.
> See also: `unzip`.
> More information: <https://manned.org/zip>.

- Add files/directories to a specific archive:

`zip {{[-r|--recurse-paths]}} {{path/to/compressed.zip}} {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- Remove files/directories from a specific archive:

`zip {{[-d|--delete]}} {{path/to/compressed.zip}} {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- Archive files/directories excluding specified ones:

`zip {{[-r|--recurse-paths]}} {{path/to/compressed.zip}} {{path/to/file_or_directory1 path/to/file_or_directory2 ...}} {{[-x|--exclude]}} {{path/to/excluded_files_or_directories}}`

- Archive files/directories with a specific compression level (`0` - the lowest, `9` - the highest):

`zip {{[-r|--recurse-paths]}} -{{0..9}} {{path/to/compressed.zip}} {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- Create an encrypted archive with a specific password:

`zip {{[-re|--recurse-paths --encrypt]}} {{path/to/compressed.zip}} {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- Archive files/directories to a multi-part split Zip archive (e.g. 3 GB parts):

`zip {{[-rs|--recurse-paths --split-size]}} {{3g}} {{path/to/compressed.zip}} {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- Print a specific archive contents:

`zip {{[-sf|--show-files]}} {{path/to/compressed.zip}}`

## unzip

> Extract files/directories from Zip archives.
> See also: `zip`.
> More information: <https://manned.org/unzip>.

- Extract all files/directories from a specific archive into the current directory:

`unzip {{path/to/archive}}.zip`

- Extract files/directories from an archive to a specific directory:

`unzip {{path/to/archive}}.zip -d {{path/to/output}}`

- Extract files/directories from an archive to `stdout` alongside the extracted file names:

`unzip -c {{path/to/archive}}.zip`

- Extract an archive created on Windows, containing files with non-ASCII (e.g. Chinese or Japanese characters) filenames:

`unzip -O {{gbk}} {{path/to/archive}}.zip`

- List the contents of a specific archive without extracting them:

`unzip -l {{path/to/archive}}.zip`

- Extract specific files from an archive into the current directory, discarding any directory paths:

`unzip -j {{path/to/archive}}.zip {{path/to/file1_in_archive path/to/file2_in_archive ...}}`

## apt

> Package manager for Debian-based distributions.
> Intended as a user-friendly alternative to `apt-get` for interactive use.
> For equivalent commands in other package managers, see <https://wiki.archlinux.org/title/Pacman/Rosetta>.
> More information: <https://manned.org/apt.8>.

- Update the list of available packages and versions (recommended before running other `apt` commands):

`sudo apt update`

- Search packages by name or description:

`apt search {{package}}`

- Search packages by name only (supports wildcards like `*`):

`apt list {{package}}`

- Show detailed information about a package:

`apt show {{package}}`

- Install a package, or update it to the latest version:

`sudo apt install {{package}}`

- Remove a package (use `purge` instead to also remove configuration files):

`sudo apt remove {{package}}`

- Upgrade all installed packages to their latest versions:

`sudo apt upgrade`

- List all installed packages:

`apt list {{[-i|--installed]}}`

## apt-get

> Debian and Ubuntu package management utility.
> Search for packages using `apt-cache`.
> It is recommended to use `apt` when used interactively in Ubuntu versions 16.04 and later.
> More information: <https://manned.org/apt-get.8>.

- Update the list of available packages and versions (it's recommended to run this before other `apt-get` commands):

`sudo apt-get update`

- Install a package, or update it to the latest available version:

`sudo apt-get install {{package}}`

- Remove a package:

`sudo apt-get remove {{package}}`

- Remove a package and its configuration files:

`sudo apt-get purge {{package}}`

- Upgrade all installed packages to their newest available versions:

`sudo apt-get upgrade`

- Clean the local repository - removing package files (`.deb`) from interrupted downloads that can no longer be downloaded:

`sudo apt-get autoclean`

- Remove all packages that are no longer needed:

`sudo apt-get autoremove`

- Upgrade installed packages (like `upgrade`), but remove obsolete packages and install additional packages to meet new dependencies:

`sudo apt-get dist-upgrade`

## dpkg

> Debian package manager.
> For equivalent commands in other package managers, see <https://wiki.archlinux.org/title/Pacman/Rosetta>.
> Some subcommands such as `deb` have their own usage documentation.
> More information: <https://manned.org/dpkg>.

- Install a package:

`sudo dpkg {{[-i|--install]}} {{path/to/file.deb}}`

- Remove a package:

`sudo dpkg {{[-r|--remove]}} {{package}}`

- List installed packages:

`dpkg {{[-l|--list]}} {{pattern}}`

- List a package's contents:

`dpkg {{[-L|--listfiles]}} {{package}}`

- List contents of a local package file:

`dpkg {{[-c|--contents]}} {{path/to/file.deb}}`

- Find out which package owns a file:

`dpkg {{[-S|--search]}} {{path/to/file}}`

- Purge an installed or already removed package, including configuration:

`sudo dpkg {{[-P|--purge]}} {{package}}`

## snap

> `snap` can refer to multiple commands with the same name.

- View documentation for the packaging solution:

`tldr snap.pkg`

- View documentation for the European Space Agency Earth observation data processing tool:

`tldr snap.esa`

## tmux

> Terminal multiplexer.
> It allows multiple sessions with windows, panes, and more.
> See also: `zellij`, `screen`, `herdr`.
> More information: <https://github.com/tmux/tmux>.

- Start a new session:

`tmux`

- Start a new named [s]ession:

`tmux {{[new|new-session]}} -s {{name}}`

- List existing sessions:

`tmux {{[ls|list-sessions]}}`

- Attach to a named session ([t]arget can be omitted to attach to the most recently used session):

`tmux {{[a|attach]}} -t {{name}}`

- Detach from the current session (inside a tmux session):

`<Ctrl b><d>`

- Create a new window (inside a tmux session):

`<Ctrl b><c>`

- Switch between sessions and windows (inside a tmux session):

`<Ctrl b><w>`

- Kill a session by [t]arget name:

`tmux kill-session -t {{name}}`

## screen

> Hold a session open on a remote server. Manage multiple windows with a single SSH connection.
> See also: `tmux`, `zellij`, `herdr`.
> More information: <https://manned.org/screen>.

- Start a new screen session:

`screen`

- Start a new named screen session:

`screen -S {{session_name}}`

- Start a new daemon and log the output to `screenlog.x`:

`screen -dmLS {{session_name}} {{command}}`

- Show open screen sessions:

`screen -ls`

- Reattach to an open screen:

`screen -r {{session_name}}`

- Detach from inside a screen:

`<Ctrl a><d>`

- Kill the current screen session:

`<Ctrl a><k>`

- Kill a detached screen:

`screen -X -S {{session_name}} quit`
