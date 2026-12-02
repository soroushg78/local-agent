# GNU Bash: Using History Interactively ¶
 

This chapter describes how to use the GNU History Library interactively, from a user’s standpoint. It should be considered a user’s guide. For information on using the GNU History Library in other programs, see the GNU Readline Library Manual.   
- Bash History Facilities 
- Bash History Builtins 
- History Expansion     

## Bash History Facilities ¶

   

When the `-o history` option to the `set` builtin is enabled (see The Set Builtin), the shell provides access to the command history, the list of commands previously typed. The value of the `HISTSIZE` shell variable is used as the number of commands to save in a history list: the shell saves the text of the last `$HISTSIZE` commands (default 500). The shell stores each command in the history list prior to parameter and variable expansion but after history expansion is performed, subject to the values of the shell variables `HISTIGNORE` and `HISTCONTROL`.  

When the shell starts up, Bash initializes the history list by reading history entries from the file named by the `HISTFILE` variable (default `~/.bash_history`). This is referred to as the history file. The history file is truncated, if necessary, to contain no more than the number of history entries specified by the value of the `HISTFILESIZE` variable. If `HISTFILESIZE` is unset, or set to null, a non-numeric value, or a numeric value less than zero, the history file is not truncated.  

When the history file is read, lines beginning with the history comment character followed immediately by a digit are interpreted as timestamps for the following history entry. These timestamps are optionally displayed depending on the value of the `HISTTIMEFORMAT` variable (see Bash Variables). When present, history timestamps delimit history entries, making multi-line entries possible.  

When a shell with history enabled exits, Bash copies the last `$HISTSIZE` entries from the history list to the file named by `$HISTFILE`. If the `histappend` shell option is set (see Bash Builtin Commands), Bash appends the entries to the history file, otherwise it overwrites the history file. If `HISTFILE` is unset or null, or if the history file is unwritable, the history is not saved. After saving the history, Bash truncates the history file to contain no more than `$HISTFILESIZE` lines as described above.  

If the `HISTTIMEFORMAT` variable is set, the shell writes the timestamp information associated with each history entry to the history file, marked with the history comment character, so timestamps are preserved across shell sessions. When the history file is read, lines beginning with the history comment character followed immediately by a digit are interpreted as timestamps for the following history entry. As above, when using `HISTTIMEFORMAT`, the timestamps delimit multi-line history entries.  

The `fc` builtin command will list or edit and re-execute a portion of the history list. The `history` builtin can display or modify the history list and manipulate the history file. When using command-line editing, search commands are available in each editing mode that provide access to the history list (see Commands For Manipulating The History).  

The shell allows control over which commands are saved on the history list. The `HISTCONTROL` and `HISTIGNORE` variables are used to save only a subset of the commands entered. If the `cmdhist` shell option is enabled, the shell attempts to save each line of a multi-line command in the same history entry, adding semicolons where necessary to preserve syntactic correctness. The `lithist` shell option modifies `cmdhist` by saving the command with embedded newlines instead of semicolons. The `shopt` builtin is used to set these options. See The Shopt Builtin, for a description of `shopt`.      

## Bash History Builtins ¶

  

Bash provides two builtin commands which manipulate the history list and history file.   `fc` ¶  
```bash
fc [-e ename] [-lnr] [first] [last]
fc -s [pat=rep] [command]

```
 

The first form selects a range of commands from first to last from the history list and displays or edits and re-executes them. Both first and last may be specified as a string (to locate the most recent command beginning with that string) or as a number (an index into the history list, where a negative number is used as an offset from the current command number).  

When listing, a first or last of 0 is equivalent to -1 and -0 is equivalent to the current command (usually the `fc` command); otherwise 0 is equivalent to -1 and -0 is invalid.  

If last is not specified, it is set to the current command for listing and to first otherwise. If first is not specified, it is set to the previous command for editing and −16 for listing.  

If the `-l` flag is supplied, the commands are listed on standard output. The `-n` flag suppresses the command numbers when listing. The `-r` flag reverses the order of the listing.  

Otherwise, `fc` invokes the editor named by ename on a file containing those commands. If ename is not supplied, `fc` uses the value of the following variable expansion: `${FCEDIT:-${EDITOR:-vi}}`. This says to use the value of the `FCEDIT` variable if set, or the value of the `EDITOR` variable if that is set, or `vi` if neither is set. When editing is complete, `fc` reads the file of edited commands and echoes and executes them.  

In the second form, `fc` re-executes command after replacing each instance of pat in the selected command with rep. command is interpreted the same as first above.  

A useful alias to use with the `fc` command is `r='fc -s'`, so that typing ‘`r cc`’ runs the last command beginning with `cc` and typing ‘`r`’ re-executes the last command (see Aliases).  

If the first form is used, the return value is zero unless an invalid option is encountered or first or last specify history lines out of range. When editing and re-executing a file of commands, the return value is the value of the last command executed or failure if an error occurs with the temporary file. If the second form is used, the return status is that of the re-executed command, unless command does not specify a valid history entry, in which case `fc` returns a non-zero status.   `history` ¶  
```bash
history [n]
history -c
history -d offset
history -d start-end
history [-anrw] [filename]
history -ps arg

```
 

With no options, display the history list with numbers. Entries prefixed with a ‘`*`’ have been modified. An argument of n lists only the last n entries. If the shell variable `HISTTIMEFORMAT` is set and not null, it is used as a format string for `strftime`(3) to display the time stamp associated with each displayed history entry. If `history` uses `HISTTIMEFORMAT`, it does not print an intervening space between the formatted time stamp and the history entry.  

Options, if supplied, have the following meanings:   `-c` 

Clear the history list. This may be combined with the other options to replace the history list.   `-d offset` 

Delete the history entry at position offset. If offset is positive, it should be specified as it appears when the history is displayed. If offset is negative, it is interpreted as relative to one greater than the last history position, so negative indices count back from the end of the history, and an index of ‘`-1`’ refers to the current `history -d` command.   `-d start-end` 

Delete the range of history entries between positions start and end, inclusive. Positive and negative values for start and end are interpreted as described above.   `-a` 

Append the "new" history lines to the history file. These are history lines entered since the beginning of the current Bash session, but not already appended to the history file.   `-n` 

Read the history lines not already read from the history file and add them to the current history list. These are lines appended to the history file since the beginning of the current Bash session.   `-r` 

Read the history file and append its contents to the history list.   `-w` 

Write the current history list to the history file, overwriting the history file.   `-p` 

Perform history substitution on the args and display the result on the standard output, without storing the results in the history list.   `-s` 

Add the args to the end of the history list as a single entry. The last command in the history list is removed before adding the args.    

If a filename argument is supplied with any of the `-w`, `-r`, `-a`, or `-n` options, Bash uses filename as the history file. If not, it uses the value of the `HISTFILE` variable. If `HISTFILE` is unset or null, these options have no effect.  

If the `HISTTIMEFORMAT` variable is set, `history` writes the time stamp information associated with each history entry to the history file, marked with the history comment character as described above. When the history file is read, lines beginning with the history comment character followed immediately by a digit are interpreted as timestamps for the following history entry.  

The return value is 0 unless an invalid option is encountered, an error occurs while reading or writing the history file, an invalid offset or range is supplied as an argument to `-d`, or the history expansion supplied as an argument to `-p` fails.        

## History Expansion ¶

  

The shell provides a history expansion feature that is similar to the history expansion provided by `csh` (also referred to as history substitution where appropriate). This section describes the syntax used to manipulate the history information.  

History expansion is enabled by default for interactive shells, and can be disabled using the `+H` option to the `set` builtin command (see The Set Builtin). Non-interactive shells do not perform history expansion by default, but it can be enabled with `set -H`.  

History expansions introduce words from the history list into the input stream, making it easy to repeat commands, insert the arguments to a previous command into the current input line, or fix errors in previous commands quickly.  

History expansion is performed immediately after a complete line is read, before the shell breaks it into words, and is performed on each line individually. Bash attempts to inform the history expansion functions about quoting still in effect from previous lines.  

History expansion takes place in two parts. The first is to determine which entry from the history list should be used during substitution. The second is to select portions of that entry to include into the current one.  

The entry selected from the history is called the event, and the portions of that entry that are acted upon are words. Various modifiers are available to manipulate the selected words. The entry is split into words in the same fashion that Bash does when reading input, so that several words surrounded by quotes are considered one word. The event designator selects the event, the optional word designator selects words from the event, and various optional modifiers are available to manipulate the selected words.  

History expansions are introduced by the appearance of the history expansion character, which is ‘`!`’ by default. History expansions may appear anywhere in the input, but do not nest.  

History expansion implements shell-like quoting conventions: a backslash can be used to remove the special handling for the next character; single quotes enclose verbatim sequences of characters, and can be used to inhibit history expansion; and characters enclosed within double quotes may be subject to history expansion, since backslash can escape the history expansion character, but single quotes may not, since they are not treated specially within double quotes.  

When using the shell, only ‘`\`’ and ‘`'`’ may be used to escape the history expansion character, but the history expansion character is also treated as quoted if it immediately precedes the closing double quote in a double-quoted string.  

Several characters inhibit history expansion if found immediately following the history expansion character, even if it is unquoted: space, tab, newline, carriage return, ‘`=`’, and the other shell metacharacters.  

There is a special abbreviation for substitution, active when the quick substitution character (described above under `histchars`) is the first character on the line. It selects the previous history list entry, using an event designator equivalent to `!!`, and substitutes one string for another in that entry. It is described below (see Event Designators). This is the only history expansion that does not begin with the history expansion character.  

Several shell options settable with the `shopt` builtin (see The Shopt Builtin) modify history expansion behavior If the `histverify` shell option is enabled, and Readline is being used, history substitutions are not immediately passed to the shell parser. Instead, the expanded line is reloaded into the Readline editing buffer for further modification. If Readline is being used, and the `histreedit` shell option is enabled, a failed history expansion is reloaded into the Readline editing buffer for correction.  

The `-p` option to the `history` builtin command shows what a history expansion will do before using it. The `-s` option to the `history` builtin may be used to add commands to the end of the history list without actually executing them, so that they are available for subsequent recall. This is most useful in conjunction with Readline.  

The shell allows control of the various characters used by the history expansion mechanism with the `histchars` variable, as explained above (see Bash Variables). The shell uses the history comment character to mark history timestamps when writing the history file.   
- Event Designators 
- Word Designators 
- Modifiers     

### Event Designators ¶

  

An event designator is a reference to an entry in the history list. The event designator consists of the portion of the word beginning with the history expansion character, and ending with the word designator if one is present, or the end of the word. Unless the reference is absolute, events are relative to the current position in the history list.    `!` 

Start a history substitution, except when followed by a space, tab, the end of the line, ‘`=`’, or the rest of the shell metacharacters defined above (see Definitions).   `!n` 

Refer to history list entry n.   `!-n` 

Refer to the history entry minus n.   `!!` 

Refer to the previous entry. This is a synonym for ‘`!-1`’.   `!string` 

Refer to the most recent command preceding the current position in the history list starting with string.   `!?string[?]` 

Refer to the most recent command preceding the current position in the history list containing string. The trailing ‘`?`’ may be omitted if the string is followed immediately by a newline. If string is missing, this uses the string from the most recent search; it is an error if there is no previous search string.   `^string1^string2^` 

Quick Substitution. Repeat the last command, replacing string1 with string2. Equivalent to `!!:s^string1^string2^`.   `!#` 

The entire command line typed so far.        

### Word Designators ¶

 

Word designators are used to select desired words from the event. They are optional; if the word designator isn’t supplied, the history expansion uses the entire event. A ‘`:`’ separates the event specification from the word designator. It may be omitted if the word designator begins with a ‘`^`’, ‘`$`’, ‘`*`’, ‘`-`’, or ‘`%`’. Words are numbered from the beginning of the line, with the first word being denoted by 0 (zero). That first word is usually the command word, and the arguments begin with the second word. Words are inserted into the current line separated by single spaces.  

For example,   `!!` 

designates the preceding command. When you type this, the preceding command is repeated in toto.   `!!:$` 

designates the last word of the preceding command. This may be shortened to `!$`.   `!fi:2` 

designates the second argument of the most recent command starting with the letters `fi`.   

Here are the word designators:   `0 (zero)` 

The `0`th word. For the shell, and many other, applications, this is the command word.   `n` 

The nth word.   `^` 

The first argument: word 1.   `$` 

The last word. This is usually the last argument, but expands to the zeroth word if there is only one word in the line.   `%` 

The first word matched by the most recent ‘`?string?`’ search, if the search string begins with a character that is part of a word. By default, searches begin at the end of each line and proceed to the beginning, so the first word matched is the one closest to the end of the line.   `x-y` 

A range of words; ‘`-y`’ abbreviates ‘`0-y`’.   `*` 

All of the words, except the `0`th. This is a synonym for ‘`1-$`’. It is not an error to use ‘`*`’ if there is just one word in the event; it expands to the empty string in that case.   `x*` 

Abbreviates ‘`x-$`’.   `x-` 

Abbreviates ‘`x-$`’ like ‘`x*`’, but omits the last word. If ‘`x`’ is missing, it defaults to 0.    

If a word designator is supplied without an event specification, the previous command is used as the event, equivalent to `!!`.      

### Modifiers ¶

 

After the optional word designator, you can add a sequence of one or more of the following modifiers, each preceded by a ‘`:`’. These modify, or edit, the word or words selected from the history event.   `h` 

Remove a trailing filename component, leaving only the head.   `t` 

Remove all leading filename components, leaving the tail.   `r` 

Remove a trailing suffix of the form ‘`.suffix`’, leaving the basename.   `e` 

Remove all but the trailing suffix.   `p` 

Print the new command but do not execute it.   `q` 

Quote the substituted words, escaping further substitutions.   `x` 

Quote the substituted words as with ‘`q`’, but break into words at spaces, tabs, and newlines. The ‘`q`’ and ‘`x`’ modifiers are mutually exclusive; expansion uses the last one supplied.   `s/old/new/` 

Substitute new for the first occurrence of old in the event line. Any character may be used as the delimiter in place of ‘`/`’. The delimiter may be quoted in old and new with a single backslash. If ‘`&`’ appears in new, it is replaced with old. A single backslash quotes the ‘`&`’ in old and new. If old is null, it is set to the last old substituted, or, if no previous history substitutions took place, the last string in a !?string`[?]` search. If new is null, each matching old is deleted. The final delimiter is optional if it is the last character on the input line.   `&` 

Repeat the previous substitution.   `g` `a` 

Cause changes to be applied over the entire event line. This is used in conjunction with ‘`s`’, as in `gs/old/new/`, or with ‘`&`’.   `G` 

Apply the following ‘`s`’ or ‘`&`’ modifier once to each word in the event.
