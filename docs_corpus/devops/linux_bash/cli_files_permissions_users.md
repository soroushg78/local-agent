# Linux CLI Reference: Files Permissions Users


## ls

> List directory contents.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/ls-invocation.html>.

- List files one per line:

`ls -1`

- List all files, including hidden files:

`ls {{[-a|--all]}}`

- List files with a trailing symbol to indicate file type (directory/, symbolic_link@, executable*, ...):

`ls {{[-F|--classify]}}`

- List all files in [l]ong format (permissions, ownership, size, and modification date):

`ls {{[-la|-l --all]}}`

- List files in [l]ong format with size displayed using human-readable units (KiB, MiB, GiB):

`ls {{[-lh|-l --human-readable]}}`

- List files in [l]ong format, sorted by [S]ize (descending) recursively:

`ls {{[-lSR|-lS --recursive]}}`

- List files in [l]ong format, sorted by [t]ime the file was modified and in reverse order (oldest first):

`ls {{[-ltr|-lt --reverse]}}`

- Only list directories:

`ls {{[-d|--directory]}} */`

## chmod

> Change the access permissions of a file or directory.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/chmod-invocation.html>.

- Give the [u]ser who owns a file the right to e[x]ecute it:

`chmod u+x {{path/to/file}}`

- Give the [u]ser rights to [r]ead and [w]rite to a file/directory:

`chmod u+rw {{path/to/file_or_directory}}`

- Remove e[x]ecutable rights from the [g]roup and [o]thers:

`chmod g-x,o-x {{path/to/file}}`

- Give [a]ll users rights to [r]ead and e[x]ecute:

`chmod a+rx {{path/to/file}}`

- Give [o]thers (not in the file owner's group) the same rights as the [g]roup:

`chmod o=g {{path/to/file}}`

- Remove all rights from [o]thers:

`chmod o= {{path/to/file}}`

- Set rights using the octal notation:

`chmod {{644}} {{path/to/file}}`

- Recursively give [a]ll users [r]ead permissions to files. Also give e[X]ecute permissions to files that have at least one execution permission and to all sub-directories:

`chmod {{[-R|--recursive]}} a+rX {{path/to/directory}}`

## chown

> Change user and group ownership of files and directories.
> See also: `chgrp`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/chown-invocation.html>.

- Change the owner user of a file/directory:

`sudo chown {{user}} {{path/to/file_or_directory}}`

- Change the owner user and group of a file/directory:

`sudo chown {{user}}:{{group}} {{path/to/file_or_directory}}`

- Change the owner user and group to both have the name `user`:

`sudo chown {{user}}: {{path/to/file_or_directory}}`

- Change the group of a file to a group that the current user belongs to:

`chown :{{group}} {{path/to/file_or_directory}}`

- Recursively change the owner of a directory and its contents:

`sudo chown {{[-R|--recursive]}} {{user}} {{path/to/directory}}`

- Change the owner of a symbolic link:

`sudo chown {{[-h|--no-dereference]}} {{user}} {{path/to/symlink}}`

- Change the owner of a file/directory to match a reference file:

`sudo chown --reference {{path/to/reference_file}} {{path/to/file_or_directory}}`

## chgrp

> Change group ownership of files and directories.
> See also: `chown`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/chgrp-invocation.html>.

- Change the owner group of a file/directory:

`chgrp {{group}} {{path/to/file_or_directory}}`

- Recursively change the owner group of a directory and its contents:

`chgrp {{[-R|--recursive]}} {{group}} {{path/to/directory}}`

- Change the owner group of a symbolic link:

`chgrp {{[-h|--no-dereference]}} {{group}} {{path/to/symlink}}`

- Change the owner group of a file/directory to match a reference file:

`chgrp --reference {{path/to/reference_file}} {{path/to/file_or_directory}}`

## umask

> Manage the read/write/execute permissions that are masked out (i.e. restricted) for newly created files by the user.
> More information: <https://www.gnu.org/software/bash/manual/bash.html#index-umask>.

- Display the current mask in octal notation:

`umask`

- Display the current mask in symbolic (human-readable) mode:

`umask -S`

- Change the mask symbolically to allow read permission for all users (the rest of the mask bits are unchanged):

`umask {{a+r}}`

- Set the mask (using octal) to restrict no permissions for the file's owner, and restrict all permissions for everyone else:

`umask {{077}}`

## ln

> Create links to files and directories.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/ln-invocation.html>.

- Create a symbolic link to a file or directory:

`ln {{[-s|--symbolic]}} /{{path/to/file_or_directory}} {{path/to/symlink}}`

- Create a symbolic link relative to where the link is located:

`ln {{[-s|--symbolic]}} {{path/to/file_or_directory}} {{path/to/symlink}}`

- Overwrite an existing symbolic link to point to a different file:

`ln {{[-sf|--symbolic --force]}} /{{path/to/new_file}} {{path/to/symlink}}`

- Create a hard link to a file:

`ln /{{path/to/file}} {{path/to/hardlink}}`

## mkdir

> Create directories and set their permissions.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/mkdir-invocation.html>.

- Create specific directories:

`mkdir {{path/to/directory1 path/to/directory2 ...}}`

- Create specific directories and their parents if needed:

`mkdir {{[-p|--parents]}} {{path/to/directory1 path/to/directory2 ...}}`

- Create directories with specific permissions:

`mkdir {{[-m|--mode]}} {{u=rwx,g=rw,o=r}} {{path/to/directory1 path/to/directory2 ...}}`

- Create multiple nested directories recursively:

`mkdir {{[-p|--parents]}} {{path/to/{a,b}/{x,y,z}/{h,i,j}}}`

## rm

> Remove files or directories.
> See also: `rmdir`, `trash`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/rm-invocation.html>.

- Remove specific files:

`rm {{path/to/file1 path/to/file2 ...}}`

- Remove specific files ignoring nonexistent ones:

`rm {{[-f|--force]}} {{path/to/file1 path/to/file2 ...}}`

- Remove specific files interactively prompting before each removal:

`rm {{[-i|--interactive]}} {{path/to/file1 path/to/file2 ...}}`

- Remove specific files printing info about each removal:

`rm {{[-v|--verbose]}} {{path/to/file1 path/to/file2 ...}}`

- Remove specific files and directories recursively:

`rm {{[-r|--recursive]}} {{path/to/file_or_directory1 path/to/file_or_directory2 ...}}`

- Remove empty directories (this is considered the safe method):

`rm {{[-d|--dir]}} {{path/to/directory}}`

## cp

> Copy files and directories.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/cp-invocation.html>.

- Copy a file to another location:

`cp {{path/to/source_file}} {{path/to/target_file}}`

- Copy a file into another directory, keeping the filename:

`cp {{path/to/source_file}} {{path/to/target_parent_directory}}`

- Recursively copy a directory's contents to another location (if the destination exists, the directory is copied inside it):

`cp {{[-r|--recursive]}} {{path/to/source_directory}} {{path/to/target_directory}}`

- Copy a directory recursively, in verbose mode (shows files as they are copied) and preserve permission, timestamps, and symlinks:

`cp {{[-vra|--verbose --recursive --archive]}} {{path/to/source_directory}} {{path/to/target_directory}}`

- Copy multiple files at once to a directory:

`cp {{[-t|--target-directory]}} {{path/to/destination_directory}} {{path/to/file1 path/to/file2 ...}}`

- Copy all files with a specific extension to another location, in interactive mode (prompts user before overwriting):

`cp {{[-i|--interactive]}} {{*.ext}} {{path/to/target_directory}}`

- Follow symbolic links before copying:

`cp {{[-L|--dereference]}} {{link}} {{path/to/target_directory}}`

- Use the path to the source files given from the command line, creating any missing intermediate directories when copying:

`cp --parents {{source/path/to/file}} {{path/to/target_directory}}`

## mv

> Move or rename files and directories.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/mv-invocation.html>.

- Rename a file or directory when the target is not an existing directory:

`mv {{path/to/source}} {{path/to/target}}`

- Move a file or directory into an existing directory:

`mv {{path/to/source}} {{path/to/existing_directory}}`

- Move multiple files into an existing directory, keeping the filenames unchanged:

`mv {{path/to/source1 path/to/source2 ...}} {{path/to/existing_directory}}`

- Do not prompt for confirmation before overwriting existing files:

`mv {{[-f|--force]}} {{path/to/source}} {{path/to/target}}`

- Prompt for confirmation interactively before overwriting existing files, regardless of file permissions:

`mv {{[-i|--interactive]}} {{path/to/source}} {{path/to/target}}`

- Do not overwrite existing files at the target:

`mv {{[-n|--no-clobber]}} {{path/to/source}} {{path/to/target}}`

- Move files in verbose mode, showing files after they are moved:

`mv {{[-v|--verbose]}} {{path/to/source}} {{path/to/target}}`

- Specify target directory so that you can use external tools to gather movable files:

`{{find /var/log -type f -name '*.log' -print0}} | {{xargs -0}} mv {{[-t|--target-directory]}} {{path/to/target_directory}}`

## touch

> Create files and set access/modification times.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/touch-invocation.html>.

- Create specific files or update their timestamps if they already exist:

`touch {{path/to/file1 path/to/file2 ...}}`

- Set the file [a]ccess or [m]odification times to the current one and don't create file if it doesn't exist:

`touch {{[-c|--no-create]}} {{-a|-m}} {{path/to/file1 path/to/file2 ...}}`

- Set the file [t]ime to a specific value and don't create file if it doesn't exist:

`touch {{[-c|--no-create]}} -t {{YYYYMMDDHHMM.SS}} {{path/to/file1 path/to/file2 ...}}`

- Set the files' timestamp to the reference file's timestamp, and do not create the file if it does not exist:

`touch {{[-c|--no-create]}} {{[-r|--reference]}} {{path/to/reference_file}} {{path/to/file1 path/to/file2 ...}}`

- Set the timestamp by parsing a string:

`touch {{[-d|--date]}} "{{last year|5 hours|next thursday|nov 14|...}}" {{path/to/file}}`

- Create multiple files with an increasing number:

`touch {{path/to/file{1..10}}}`

- Create multiple files with a letter range:

`touch {{path/to/file{a..z}}}`

## stat

> Display file and filesystem information.
> See also: `file`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/stat-invocation.html>.

- Display properties about a specific file such as size, permissions, creation date, and access date among others:

`stat {{path/to/file}}`

- Display properties about a specific file, only showing the raw result data without labels:

`stat {{[-t|--terse]}} {{path/to/file}}`

- Display information about the filesystem where a specific file is located:

`stat {{[-f|--file-system]}} {{path/to/file}}`

- Show only octal file permissions:

`stat {{[-c|--format]}} "%a %n" {{path/to/file}}`

- Show the owner and group of a specific file:

`stat {{[-c|--format]}} "%U %G" {{path/to/file}}`

- Show the size of a specific file in bytes:

`stat {{[-c|--format]}} "%s %n" {{path/to/file}}`

## file

> Determine file type.
> See also: `stat`.
> More information: <https://manned.org/file>.

- Give a description of the type of the specified file:

`file {{path/to/file}}`

- Do not print the filepath:

`file {{[-b|--brief]}} {{path/to/file}}`

- Look inside a zipped file and determine the file type(s) inside:

`file {{[-z|--uncompress]}} {{path/to/file.zip}}`

- Allow `file` to work with special or device files:

`file {{[-s|--special-files]}} {{path/to/file}}`

- Don't stop at first file type match; keep going until the end of the file:

`file {{[-k|--keep-going]}} {{path/to/file}}`

- Determine the MIME encoding type of a file:

`file {{[-i|--mime]}} {{path/to/file}}`

## useradd

> Create a new user.
> See also: `users`, `userdel`, `usermod`.
> More information: <https://manned.org/useradd>.

- Create a new user:

`sudo useradd {{username}}`

- Create a new user with the specified user ID:

`sudo useradd {{[-u|--uid]}} {{user_id}} {{username}}`

- Create a new user with the specified shell:

`sudo useradd {{[-s|--shell]}} {{path/to/shell}} {{username}}`

- Create a new user belonging to additional groups (mind the lack of whitespace):

`sudo useradd {{[-G|--groups]}} {{group1,group2,...}} {{username}}`

- Create a new user with the default home directory:

`sudo useradd {{[-m|--create-home]}} {{username}}`

- Create a new user with the home directory filled by template directory files:

`sudo useradd {{[-k|--skel]}} {{path/to/template_directory}} {{[-m|--create-home]}} {{username}}`

- Create a new system user without the home directory:

`sudo useradd {{[-r|--system]}} {{username}}`

## usermod

> Modify a user account.
> See also: `users`, `useradd`, `userdel`.
> More information: <https://manned.org/usermod>.

- Change a username:

`sudo usermod {{[-l|--login]}} {{new_username}} {{username}}`

- Change a user ID:

`sudo usermod {{[-u|--uid]}} {{user_id}} {{username}}`

- Change a user shell:

`sudo usermod {{[-s|--shell]}} {{path/to/shell}} {{username}}`

- Add a user to supplementary groups (mind the lack of whitespace):

`sudo usermod {{[-aG|--append --groups]}} {{group1,group2,...}} {{username}}`

- Remove a user from specific groups:

`sudo usermod {{[-rG|--remove --groups]}} {{group1,group2,...}} {{username}}`

- Change a user home directory:

`sudo usermod {{[-m|--move-home]}} {{[-d|--home]}} {{path/to/new_home}} {{username}}`

- Lock an account:

`sudo usermod {{[-L|--lock]}} {{username}}`

- Unlock an account:

`sudo usermod {{[-U|--unlock]}} {{username}}`

## userdel

> Remove a user account or remove a user from a group.
> See also: `users`, `useradd`, `usermod`.
> More information: <https://manned.org/userdel>.

- Remove a user:

`sudo userdel {{username}}`

- Remove a user in other root directory:

`sudo userdel {{[-R|--root]}} {{path/to/other_root}} {{username}}`

- Remove a user along with the home directory and mail spool:

`sudo userdel {{[-r|--remove]}} {{username}}`

## groupadd

> Add user groups to the system.
> See also: `groups`, `groupdel`, `groupmod`.
> More information: <https://manned.org/groupadd>.

- Create a new group:

`sudo groupadd {{group_name}}`

- Create a new system group:

`sudo groupadd {{[-r|--system]}} {{group_name}}`

- Create a new group with the specific groupid:

`sudo groupadd {{[-g|--gid]}} {{group_id}} {{group_name}}`

## passwd

> Change a user's password.
> See also: `chpasswd`.
> More information: <https://manned.org/passwd>.

- Change the password of the current user interactively:

`passwd`

- Change the password of a specific user:

`sudo passwd {{username}}`

- Get the current status of the user:

`passwd {{[-S|--status]}}`

- Make the password of the account blank (it will set the named account passwordless):

`passwd {{[-d|--delete]}}`

- Set password programmatically (ideal for install scripts):

`yes {{password}} | passwd`

## sudo

> Execute a single command as the superuser or another user.
> See also: `pkexec`, `run0`, `doas`.
> More information: <https://www.sudo.ws/sudo.html>.

- Run a command as the superuser:

`sudo {{less /var/log/syslog}}`

- Edit a file as the superuser with your default editor:

`sudo {{[-e|--edit]}} {{/etc/fstab}}`

- Run a command as another user and/or group:

`sudo {{[-u|--user]}} {{user}} {{[-g|--group]}} {{group}} {{id -a}}`

- Repeat the last command prefixed with `sudo` (only in Bash, Zsh, etc.):

`sudo !!`

- Launch the default shell with superuser privileges and run login-specific files (`.profile`, `.bash_profile`, etc.):

`sudo {{[-i|--login]}}`

- Launch the default shell with superuser privileges without changing the environment:

`sudo {{[-s|--shell]}}`

- Launch the default shell as the specified user, loading the user's environment and reading login-specific files (`.profile`, `.bash_profile`, etc.):

`sudo {{[-i|--login]}} {{[-u|--user]}} {{user}}`

- List the allowed (and forbidden) commands for the invoking user in longer format:

`sudo {{[-ll|--list --list]}}`

## su

> Switch shell to another user.
> More information: <https://manned.org/su>.

- Switch to superuser (requires the root password):

`su`

- Switch to a given user (requires the user's password):

`su {{username}}`

- Switch to a given user and simulate a full login shell:

`su - {{username}}`

- Execute a command as another user:

`su - {{username}} {{[-c|--command]}} "{{command}}"`

- Switch to a given user and use a specific shell (e.g., Zsh, fish, Bash):

`su {{[-s|--shell]}} /{{path/to/shell}} {{username}}`

- Display help:

`su {{[-h|--help]}}`

- Display version:

`su {{[-V|--version]}}`

## id

> Display current user and group identity.
> See also: `logname`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/id-invocation.html>.

- Display current user's ID (UID), group ID (GID), and groups to which they belong:

`id`

- Display the current user identity:

`id {{[-un|--user --name]}}`

- Display the current user identity as a number:

`id {{[-u|--user]}}`

- Display the current primary group identity:

`id {{[-gn|--group --name]}}`

- Display the current primary group identity as a number:

`id {{[-g|--group]}}`

- Display all groups the current user belongs to:

`id {{[-Gn|--groups --name]}}`

- Display an arbitrary user's ID (UID), group ID (GID), and groups to which they belong:

`id {{username}}`

- Skip name lookup and specify the UID number explicitly:

`id +{{uid_number}}`

## whoami

> This command is an alias of `id --user --name`.

- View documentation for the original command:

`tldr id`

## env

> Show the environment or run a program in a modified environment.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/env-invocation.html>.

- Show the environment:

`env`

- Run a program. Often used in scripts after the shebang (#!) for looking up the path to the program:

`env {{program}}`

- Clear the environment and run a program:

`env {{[-i|--ignore-environment]}} {{program}}`

- Remove variable from the environment and run a program:

`env {{[-u|--unset]}} {{variable}} {{program}}`

- Set a variable and run a program:

`env {{variable}}={{value}} {{program}}`

- Set one or more variables and run a program:

`env {{variable1=value variable2=value variable3=value ...}} {{program}}`

- Run a program under a different name:

`env {{[-a|--argv0]}} {{custom_name}} {{program}}`

## export

> Export shell variables to child processes.
> More information: <https://www.gnu.org/software/bash/manual/bash.html#index-export>.

- Set an environment variable:

`export {{VARIABLE}}={{value}}`

- Unset an environment variable:

`export -n {{VARIABLE}}`

- Export a [f]unction to child processes:

`export -f {{FUNCTION_NAME}}`

- Append a pathname to the environment variable `$PATH`:

`export PATH=$PATH:{{path/to/append}}`

- [p]rint a list of active exported variables in shell command form:

`export -p`

## printenv

> Print values of environment variables.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/printenv-invocation.html>.

- Display key-value pairs of all environment variables:

`printenv`

- Display the value of a specific variable:

`printenv {{HOME}}`

- Display the value of a variable and end with NUL instead of newline:

`printenv {{[-0|--null]}} {{HOME}}`
