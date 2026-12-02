# GNU Bash: Basic Shell Features ¶
  

Bash is an acronym for ‘`Bourne-Again SHell`’. The Bourne shell is the traditional Unix shell originally written by Stephen Bourne. All of the Bourne shell builtin commands are available in Bash, and the rules for evaluation and quoting are taken from the POSIX specification for the ‘standard’ Unix shell.  

This chapter briefly summarizes the shell’s ‘building blocks’: commands, control structures, shell functions, shell parameters, shell expansions, redirections, which are a way to direct input and output from and to named files, and how the shell executes commands.   
- Shell Syntax 
- Shell Commands 
- Shell Functions 
- Shell Parameters 
- Shell Expansions 
- Redirections 
- Executing Commands 
- Shell Scripts     

## Shell Syntax ¶

 

When the shell reads input, it proceeds through a sequence of operations. If the input indicates the beginning of a comment, the shell ignores the comment symbol (‘`#`’), and the rest of that line.  

Otherwise, roughly speaking, the shell reads its input and divides the input into words and operators, employing the quoting rules to select which meanings to assign various words and characters.  

The shell then parses these tokens into commands and other constructs, removes the special meaning of certain words or characters, expands others, redirects input and output as needed, executes the specified command, waits for the command’s exit status, and makes that exit status available for further inspection or processing.   
- Shell Operation 
- Quoting 
- Comments     

### Shell Operation ¶

 

The following is a brief description of the shell’s operation when it reads and executes a command. Basically, the shell does the following:   
-  Reads its input from a file (see Shell Scripts), from a string supplied as an argument to the `-c` invocation option (see Invoking Bash), or from the user’s terminal. 
-  Breaks the input into words and operators, obeying the quoting rules described in Quoting. These tokens are separated by `metacharacters`. This step performs alias expansion (see Aliases). 
-  Parses the tokens into simple and compound commands (see Shell Commands). 
-  Performs the various shell expansions (see Shell Expansions), breaking the expanded tokens into lists of filenames (see Filename Expansion) and commands and arguments. 
-  Performs any necessary redirections (see Redirections) and removes the redirection operators and their operands from the argument list. 
-  Executes the command (see Executing Commands). 
-  Optionally waits for the command to complete and collects its exit status (see Exit Status).      

### Quoting ¶

  

Quoting is used to remove the special meaning of certain characters or words to the shell. Quoting can be used to disable special treatment for special characters, to prevent reserved words from being recognized as such, and to prevent parameter expansion.  

Each of the shell metacharacters (see Definitions) has special meaning to the shell and must be quoted if it is to represent itself.  

When the command history expansion facilities are being used (see History Expansion), the history expansion character, usually ‘`!`’, must be quoted to prevent history expansion. See Bash History Facilities, for more details concerning history expansion.  

There are four quoting mechanisms: the escape character, single quotes, double quotes, and dollar-single quotes.   
- Escape Character 
- Single Quotes 
- Double Quotes 
- ANSI-C Quoting 
- Locale-Specific Translation     

### Escape Character ¶

 

A non-quoted backslash ‘`\`’ is the Bash escape character. It preserves the literal value of the next character that follows, removing any special meaning it has, with the exception of `newline`. If a `\newline` pair appears, and the backslash itself is not quoted, the `\newline` is treated as a line continuation (that is, it is removed from the input stream and effectively ignored).      

### Single Quotes ¶

 

Enclosing characters in single quotes (‘`'`’) preserves the literal value of each character within the quotes. A single quote may not occur between single quotes, even when preceded by a backslash.      

### Double Quotes ¶

 

Enclosing characters in double quotes (‘`"`’) preserves the literal value of all characters within the quotes, with the exception of ‘`$`’, ‘```’, ‘`\`’, and, when history expansion is enabled, ‘`!`’. When the shell is in POSIX mode (see Bash and POSIX), the ‘`!`’ has no special meaning within double quotes, even when history expansion is enabled. The characters ‘`$`’ and ‘```’ retain their special meaning within double quotes (see Shell Expansions). The backslash retains its special meaning only when followed by one of the following characters: ‘`$`’, ‘```’, ‘`"`’, ‘`\`’, or `newline`. Within double quotes, backslashes that are followed by one of these characters are removed. Backslashes preceding characters without a special meaning are left unmodified.  

A double quote may be quoted within double quotes by preceding it with a backslash. If enabled, history expansion will be performed unless an ‘`!`’ appearing in double quotes is escaped using a backslash. The backslash preceding the ‘`!`’ is not removed.  

The special parameters ‘`*`’ and ‘`@`’ have special meaning when in double quotes (see Shell Parameter Expansion).      

### ANSI-C Quoting ¶

   

Character sequences of the form `$'string'` are treated as a special kind of single quotes. The sequence expands to string, with backslash-escaped characters in string replaced as specified by the ANSI C standard. Backslash escape sequences, if present, are decoded as follows:   `\a` 

alert (bell)  `\b` 

backspace  `\e` `\E` 

An escape character (not in ANSI C).  `\f` 

form feed  `\n` 

newline  `\r` 

carriage return  `\t` 

horizontal tab  `\v` 

vertical tab  `\\` 

backslash  `\'` 

single quote  `\"` 

double quote  `\?` 

question mark  `\nnn` 

The eight-bit character whose value is the octal value nnn (one to three octal digits).  `\xHH` 

The eight-bit character whose value is the hexadecimal value HH (one or two hex digits).  `\uHHHH` 

The Unicode (ISO/IEC 10646) character whose value is the hexadecimal value HHHH (one to four hex digits).  `\UHHHHHHHH` 

The Unicode (ISO/IEC 10646) character whose value is the hexadecimal value HHHHHHHH (one to eight hex digits).  `\cx` 

A control-x character.   

The expanded result is single-quoted, as if the dollar sign had not been present.      

### Locale-Specific Translation ¶

     

Prefixing a double-quoted string with a dollar sign (‘`$`’), such as `$"hello, world"`, causes the string to be translated according to the current locale. The `gettext` infrastructure performs the lookup and translation, using the `LC_MESSAGES`, `TEXTDOMAINDIR`, and `TEXTDOMAIN` shell variables, as explained below. See the gettext documentation for additional details not covered here. If the current locale is `C` or `POSIX`, if there are no translations available, or if the string is not translated, the dollar sign is ignored, and the string is treated as double-quoted as described above. Since this is a form of double quoting, the string remains double-quoted by default, whether or not it is translated and replaced. If the `noexpand_translation` option is enabled using the `shopt` builtin (see The Shopt Builtin), translated strings are single-quoted instead of double-quoted.  

The rest of this section is a brief overview of how you use gettext to create translations for strings in a shell script named scriptname. There are more details in the gettext documentation.    

### Creating Internationalized Scripts ¶

   

Once you’ve marked the strings in your script that you want to translate using $"…", you create a gettext "template" file using the command   
```bash
bash --dump-po-strings scriptname > domain.pot

```
 

The domain is your message domain. It’s just an arbitrary string that’s used to identify the files gettext needs, like a package or script name. It needs to be unique among all the message domains on systems where you install the translations, so gettext knows which translations correspond to your script. You’ll use the template file to create translations for each target language. The template file conventionally has the suffix ‘`.pot`’.  

You copy this template file to a separate file for each target language you want to support (called "PO" files, which use the suffix ‘`.po`’). PO files use various naming conventions, but when you are working to translate a template file into a particular language, you first copy the template file to a file whose name is the language you want to target, with the ‘`.po`’ suffix. For instance, the Spanish translations of your strings would be in a file named ‘`es.po`’, and to get started using a message domain named "example," you would run   
```bash
cp example.pot es.po

```
 

Ultimately, PO files are often named domain.po and installed in directories that contain multiple translation files for a particular language.  

Whichever naming convention you choose, you will need to translate the strings in the PO files into the appropriate languages. This has to be done manually.  

When you have the translations and PO files complete, you’ll use the gettext tools to produce what are called "MO" files, which are compiled versions of the PO files the gettext tools use to look up translations efficiently. MO files are also called "message catalog" files. You use the `msgfmt` program to do this. For instance, if you had a file with Spanish translations, you could run   
```bash
msgfmt -o es.mo es.po

```
 

to produce the corresponding MO file.  

Once you have the MO files, you decide where to install them and use the `TEXTDOMAINDIR` shell variable to tell the gettext tools where they are. Make sure to use the same message domain to name the MO files as you did for the PO files when you install them.      

Your users will use the `LANG` or `LC_MESSAGES` shell variables to select the desired language.  

You set the `TEXTDOMAIN` variable to the script’s message domain. As above, you use the message domain to name your translation files.  

You, or possibly your users, set the `TEXTDOMAINDIR` variable to the name of a directory where the message catalog files are stored. If you install the message files into the system’s standard message catalog directory, you don’t need to worry about this variable.  

The directory where the message catalog files are stored varies between systems. Some use the message catalog selected by the `LC_MESSAGES` shell variable. Others create the name of the message catalog from the value of the `TEXTDOMAIN` shell variable, possibly adding the ‘`.mo`’ suffix. If you use the `TEXTDOMAIN` variable, you may need to set the `TEXTDOMAINDIR` variable to the location of the message catalog files, as above. It’s common to use both variables in this fashion: `$TEXTDOMAINDIR`/`$LC_MESSAGES`/LC_MESSAGES/`$TEXTDOMAIN`.mo.  

If you used that last convention, and you wanted to store the message catalog files with Spanish (es) and Esperanto (eo) translations into a local directory you use for custom translation files, you could run   
```bash
TEXTDOMAIN=example
TEXTDOMAINDIR=/usr/local/share/locale

cp es.mo ${TEXTDOMAINDIR}/es/LC_MESSAGES/${TEXTDOMAIN}.mo
cp eo.mo ${TEXTDOMAINDIR}/eo/LC_MESSAGES/${TEXTDOMAIN}.mo

```
 

When all of this is done, and the message catalog files containing the compiled translations are installed in the correct location, your users will be able to see translated strings in any of the supported languages by setting the `LANG` or `LC_MESSAGES` environment variables before running your script.       

### Comments ¶

  

In a non-interactive shell, or an interactive shell in which the `interactive_comments` option to the `shopt` builtin is enabled (see The Shopt Builtin), a word beginning with ‘`#`’ introduces a comment. A word begins at the beginning of a line, after unquoted whitespace, or after an operator. The comment causes that word and all remaining characters on that line to be ignored. An interactive shell without the `interactive_comments` option enabled does not allow comments. The `interactive_comments` option is enabled by default in interactive shells. See Interactive Shells, for a description of what makes a shell interactive.       

## Shell Commands ¶

  

A simple shell command such as `echo a b c` consists of the command itself followed by arguments, separated by spaces.  

More complex shell commands are composed of simple commands arranged together in a variety of ways: in a pipeline in which the output of one command becomes the input of a second, in a loop or conditional construct, or in some other grouping.   
- Reserved Words 
- Simple Commands 
- Pipelines 
- Lists of Commands 
- Compound Commands 
- Coprocesses 
- GNU Parallel     

### Reserved Words ¶

  

Reserved words are words that have special meaning to the shell. They are used to begin and end the shell’s compound commands.  

The following words are recognized as reserved when unquoted and the first word of a command (see below for exceptions):   `if``then``elif``else``fi``time` `for``in``until``while``do``done` `case``esac``coproc``select``function` `{``}``[[``]]``!`   

`in` is recognized as a reserved word if it is the third word of a `case` or `select` command. `in` and `do` are recognized as reserved words if they are the third word in a `for` command.      

### Simple Commands ¶

  

A simple command is the kind of command that’s executed most often. It’s just a sequence of words separated by `blank`s, terminated by one of the shell’s control operators (see Definitions). The first word generally specifies a command to be executed, with the rest of the words being that command’s arguments.  

The return status (see Exit Status) of a simple command is its exit status as provided by the POSIX 1003.1 `waitpid` function, or 128+n if the command was terminated by signal n.      

### Pipelines ¶

   

A `pipeline` is a sequence of one or more commands separated by one of the control operators ‘`|`’ or ‘`|&`’.     

The format for a pipeline is  
```bash
[time [-p]] [!] command1 [ | or |& command2 ] ...

```
 

The output of each command in the pipeline is connected via a pipe to the input of the next command. That is, each command reads the previous command’s output. This connection is performed before any redirections specified by command1.  

If ‘`|&`’ is the pipeline operator, command1’s standard error, in addition to its standard output, is connected to command2’s standard input through the pipe; it is shorthand for `2>&1 |`. This implicit redirection of the standard error to the standard output is performed after any redirections specified by command1, consistent with that shorthand.  

If the reserved word `time` precedes the pipeline, Bash prints timing statistics for the pipeline once it finishes. The statistics currently consist of elapsed (wall-clock) time and user and system time consumed by the command’s execution. The `-p` option changes the output format to that specified by POSIX. When the shell is in POSIX mode (see Bash and POSIX), it does not recognize `time` as a reserved word if the next token begins with a ‘`-`’. The value of the `TIMEFORMAT` variable is a format string that specifies how the timing information should be displayed. See Bash Variables, for a description of the available formats. Providing `time` as a reserved word permits the timing of shell builtins, shell functions, and pipelines. An external `time` command cannot time these easily.  

When the shell is in POSIX mode (see Bash and POSIX), you can use `time` by itself as a simple command. In this case, the shell displays the total user and system time consumed by the shell and its children. The `TIMEFORMAT` variable specifies the format of the time information.  

If a pipeline is not executed asynchronously (see Lists of Commands), the shell waits for all commands in the pipeline to complete.  

Each command in a multi-command pipeline, where pipes are created, is executed in its own subshell, which is a separate process (see Command Execution Environment). If the `lastpipe` option is enabled using the `shopt` builtin (see The Shopt Builtin), and job control is not active, the last element of a pipeline may be run by the shell process.  

The exit status of a pipeline is the exit status of the last command in the pipeline, unless the `pipefail` option is enabled (see The Set Builtin). If `pipefail` is enabled, the pipeline’s return status is the value of the last (rightmost) command to exit with a non-zero status, or zero if all commands exit successfully. If the reserved word ‘`!`’ precedes the pipeline, the exit status is the logical negation of the exit status as described above. If a pipeline is not executed asynchronously (see Lists of Commands), the shell waits for all commands in the pipeline to terminate before returning a value. The return status of an asynchronous pipeline is 0.      

### Lists of Commands ¶

  

A `list` is a sequence of one or more pipelines separated by one of the operators ‘`;`’, ‘`&`’, ‘`&&`’, or ‘`||`’, and optionally terminated by one of ‘`;`’, ‘`&`’, or a `newline`.  

Of these list operators, ‘`&&`’ and ‘`||`’ have equal precedence, followed by ‘`;`’ and ‘`&`’, which have equal precedence.  

A sequence of one or more newlines may appear in a `list` to delimit commands, equivalent to a semicolon.  

If a command is terminated by the control operator ‘`&`’, the shell executes the command asynchronously in a subshell. This is known as executing the command in the background, and these are referred to as asynchronous commands. The shell does not wait for the command to finish, and the return status is 0 (true). When job control is not active (see Job Control), the standard input for asynchronous commands, in the absence of any explicit redirections, is redirected from `/dev/null`.  

Commands separated by a ‘`;`’ are executed sequentially; the shell waits for each command to terminate in turn. The return status is the exit status of the last command executed.  

AND and OR lists are sequences of one or more pipelines separated by the control operators ‘`&&`’ and ‘`||`’, respectively. AND and OR lists are executed with left associativity.  

An AND list has the form  
```bash
command1 && command2

```
 

command2 is executed if, and only if, command1 returns an exit status of zero (success).  

An OR list has the form  
```bash
command1 || command2

```
 

command2 is executed if, and only if, command1 returns a non-zero exit status.  

The return status of AND and OR lists is the exit status of the last command executed in the list.      

### Compound Commands ¶

  

Compound commands are the shell programming language constructs. Each construct begins with a reserved word or control operator and is terminated by a corresponding reserved word or operator. Any redirections (see Redirections) associated with a compound command apply to all commands within that compound command unless explicitly overridden.  

In most cases a list of commands in a compound command’s description may be separated from the rest of the command by one or more newlines, and may be followed by a newline in place of a semicolon.  

Bash provides looping constructs, conditional commands, and mechanisms to group commands and execute them as a unit.   
- Looping Constructs 
- Conditional Constructs 
- Grouping Commands     

### Looping Constructs ¶

  

Bash supports the following looping constructs.  

Note that wherever a ‘`;`’ appears in the description of a command’s syntax, it may be replaced with one or more newlines.     `until` ¶ 

The syntax of the `until` command is:   
```bash
until test-commands; do consequent-commands; done

```
 

Execute consequent-commands as long as test-commands has an exit status which is not zero. The return status is the exit status of the last command executed in consequent-commands, or zero if none was executed.   `while` ¶ 

The syntax of the `while` command is:   
```bash
while test-commands; do consequent-commands; done

```
 

Execute consequent-commands as long as test-commands has an exit status of zero. The return status is the exit status of the last command executed in consequent-commands, or zero if none was executed.   `for` ¶ 

The syntax of the `for` command is:   
```bash
for name [ [in words ...] ; ] do commands; done

```
 

Expand words (see Shell Expansions), and then execute commands once for each word in the resultant list, with name bound to the current word. If ‘`in words`’ is not present, the `for` command executes the commands once for each positional parameter that is set, as if ‘`in "$@"`’ had been specified (see Special Parameters).  

The return status is the exit status of the last command that executes. If there are no items in the expansion of words, no commands are executed, and the return status is zero.  

There is an alternate form of the `for` command which is similar to the C language:   
```bash
for (( expr1 ; expr2 ; expr3 )) [;] do commands ; done

```
 

First, evaluate the arithmetic expression expr1 according to the rules described below (see Shell Arithmetic). Then, repeatedly evaluate the arithmetic expression expr2 until it evaluates to zero. Each time expr2 evaluates to a non-zero value, execute commands and evaluate the arithmetic expression expr3. If any expression is omitted, it behaves as if it evaluates to 1. The return value is the exit status of the last command in commands that is executed, or non-zero if any of the expressions is invalid.   

Use the `break` and `continue` builtins (see Bourne Shell Builtins) to control loop execution.      

### Conditional Constructs ¶

       `if` ¶ 

The syntax of the `if` command is:   
```bash
if test-commands; then
  consequent-commands;
[elif more-test-commands; then
  more-consequents;]
[else alternate-consequents;]
fi

```
 

The test-commands list is executed, and if its return status is zero, the consequent-commands list is executed. If test-commands returns a non-zero status, each `elif` list is executed in turn, and if its exit status is zero, the corresponding more-consequents is executed and the command completes. If ‘`else alternate-consequents`’ is present, and the final command in the final `if` or `elif` clause has a non-zero exit status, then alternate-consequents is executed. The return status is the exit status of the last command executed, or zero if no condition tested true.     `case` ¶ 

The syntax of the `case` command is:   
```bash
case word in
    [ [(] pattern [| pattern]...) command-list ;;]...
esac

```
 

`case` will selectively execute the command-list corresponding to the first pattern that matches word, proceeding from the first pattern to the last. The match is performed according to the rules described below in Pattern Matching. If the `nocasematch` shell option (see the description of `shopt` in The Shopt Builtin) is enabled, the match is performed without regard to the case of alphabetic characters. The ‘`|`’ is used to separate multiple patterns in a pattern list, and the ‘`)`’ operator terminates the pattern list. A pattern list and an associated command-list is known as a clause.  

Each clause must be terminated with ‘`;;`’, ‘`;&`’, or ‘`;;&`’. The word undergoes tilde expansion, parameter expansion, command substitution, process substitution, arithmetic expansion, and quote removal (see Shell Parameter Expansion) before the shell attempts to match the pattern. Each pattern undergoes tilde expansion, parameter expansion, command substitution, arithmetic expansion, process substitution, and quote removal.  

There may be an arbitrary number of `case` clauses, each terminated by a ‘`;;`’, ‘`;&`’, or ‘`;;&`’. The first pattern that matches determines the command-list that is executed. It’s a common idiom to use ‘`*`’ as the final pattern to define the default case, since that pattern will always match.  

Here is an example using `case` in a script that could be used to describe one interesting feature of an animal:   
```bash
echo -n "Enter the name of an animal: "
read ANIMAL
echo -n "The $ANIMAL has "
case $ANIMAL in
  horse | dog | cat) echo -n "four";;
  man | kangaroo ) echo -n "two";;
  *) echo -n "an unknown number of";;
esac
echo " legs."

```
 

If the ‘`;;`’ operator is used, the `case` command completes after the first pattern match. Using ‘`;&`’ in place of ‘`;;`’ causes execution to continue with the command-list associated with the next clause, if any. Using ‘`;;&`’ in place of ‘`;;`’ causes the shell to test the patterns in the next clause, if any, and execute any associated command-list if the match succeeds, continuing the case statement execution as if the pattern list had not matched.  

The return status is zero if no pattern matches. Otherwise, the return status is the exit status of the last command-list executed.   `select` ¶  

The `select` construct allows the easy generation of menus. It has almost the same syntax as the `for` command:   
```bash
select name [in words ...]; do commands; done

```
 

First, expand the list of words following `in`, generating a list of items, and print the set of expanded words on the standard error stream, each preceded by a number. If the ‘`in words`’ is omitted, print the positional parameters, as if ‘`in "$@"`’ had been specified. `select` then displays the `PS3` prompt and reads a line from the standard input. If the line consists of a number corresponding to one of the displayed words, then `select` sets the value of name to that word. If the line is empty, `select` displays the words and prompt again. If `EOF` is read, `select` completes and returns 1. Any other value read causes name to be set to null. The line read is saved in the variable `REPLY`.  

The commands are executed after each selection until a `break` command is executed, at which point the `select` command completes.  

Here is an example that allows the user to pick a filename from the current directory, and displays the name and index of the file selected.   
```bash
select fname in *;
do
	echo you picked $fname \($REPLY\)
	break;
done

```
  `((…))`  
```bash
(( expression ))

```
 

The arithmetic expression is evaluated according to the rules described below (see Shell Arithmetic). The expression undergoes the same expansions as if it were within double quotes, but unescaped double quote characters in expression are not treated specially and are removed. Since this can potentially result in empty strings, this command treats those as expressions that evaluate to 0. If the value of the expression is non-zero, the return status is 0; otherwise the return status is 1.    `[[…]]` ¶  
```bash
[[ expression ]]

```
 

Evaluate the conditional expression expression and return a status of zero (true) or non-zero (false). Expressions are composed of the primaries described below in Bash Conditional Expressions. The words between the `[[` and `]]` do not undergo word splitting and filename expansion. The shell performs tilde expansion, parameter and variable expansion, arithmetic expansion, command substitution, process substitution, and quote removal on those words. Conditional operators such as ‘`-f`’ must be unquoted to be recognized as primaries.  

When used with `[[`, the ‘`<`’ and ‘`>`’ operators sort lexicographically using the current locale.  

When the ‘`==`’ and ‘`!=`’ operators are used, the string to the right of the operator is considered a pattern and matched according to the rules described below in Pattern Matching, as if the `extglob` shell option were enabled. The ‘`=`’ operator is identical to ‘`==`’. If the `nocasematch` shell option (see the description of `shopt` in The Shopt Builtin) is enabled, the match is performed without regard to the case of alphabetic characters. The return value is 0 if the string matches (‘`==`’) or does not match (‘`!=`’) the pattern, and 1 otherwise.  

If you quote any part of the pattern, using any of the shell’s quoting mechanisms, the quoted portion is matched literally. This means every character in the quoted portion matches itself, instead of having any special pattern matching meaning.  

An additional binary operator, ‘`=~`’, is available, with the same precedence as ‘`==`’ and ‘`!=`’. When you use ‘`=~`’, the string to the right of the operator is considered a POSIX extended regular expression pattern and matched accordingly (using the POSIX `regcomp` and `regexec` interfaces usually described in regex(3)). The return value is 0 if the string matches the pattern, and 1 if it does not. If the regular expression is syntactically incorrect, the conditional expression returns 2. If the `nocasematch` shell option (see the description of `shopt` in The Shopt Builtin) is enabled, the match is performed without regard to the case of alphabetic characters.  

You can quote any part of the pattern to force the quoted portion to be matched literally instead of as a regular expression (see above). If the pattern is stored in a shell variable, quoting the variable expansion forces the entire pattern to be matched literally.  

The match succeeds if the pattern matches any part of the string. If you want to force the pattern to match the entire string, anchor the pattern using the ‘`^`’ and ‘`$`’ regular expression operators.  

For example, the following will match a line (stored in the shell variable `line`) if there is a sequence of characters anywhere in the value consisting of any number, including zero, of characters in the `space` character class, immediately followed by zero or one instances of ‘`a`’, then a ‘`b`’:   
```bash
[[ $line =~ [[:space:]]*(a)?b ]]

```
 

That means values for `line` like ‘`aab`’, ‘` aaaaaab`’, ‘`xaby`’, and ‘` ab`’ will all match, as will a line containing a ‘`b`’ anywhere in its value.  

If you want to match a character that’s special to the regular expression grammar (‘`^$|[]()\.*+?`’), it has to be quoted to remove its special meaning. This means that in the pattern ‘`xxx.txt`’, the ‘`.`’ matches any character in the string (its usual regular expression meaning), but in the pattern ‘`"xxx.txt"`’, it can only match a literal ‘`.`’.  

Likewise, if you want to include a character in your pattern that has a special meaning to the regular expression grammar, you must make sure it’s not quoted. If you want to anchor a pattern at the beginning or end of the string, for instance, you cannot quote the ‘`^`’ or ‘`$`’ characters using any form of shell quoting.  

If you want to match ‘`initial string`’ at the start of a line, the following will work:  
```bash
[[ $line =~ ^"initial string" ]]

```
 

but this will not:  
```bash
[[ $line =~ "^initial string" ]]

```
 

because in the second example the ‘`^`’ is quoted and doesn’t have its usual special meaning.  

It is sometimes difficult to specify a regular expression properly without using quotes, or to keep track of the quoting used by regular expressions while paying attention to shell quoting and the shell’s quote removal. Storing the regular expression in a shell variable is often a useful way to avoid problems with quoting characters that are special to the shell. For example, the following is equivalent to the pattern used above:   
```bash
pattern='[[:space:]]*(a)?b'
[[ $line =~ $pattern ]]

```
 

Shell programmers should take special care with backslashes, since backslashes are used by both the shell and regular expressions to remove the special meaning from the following character. This means that after the shell’s word expansions complete (see Shell Expansions), any backslashes remaining in parts of the pattern that were originally not quoted can remove the special meaning of pattern characters. If any part of the pattern is quoted, the shell does its best to ensure that the regular expression treats those remaining backslashes as literal, if they appeared in a quoted portion.  

The following two sets of commands are not equivalent:   
```bash
pattern='\.'

[[ . =~ $pattern ]]
[[ . =~ \. ]]

[[ . =~ "$pattern" ]]
[[ . =~ '\.' ]]

```
 

The first two matches will succeed, but the second two will not, because in the second two the backslash will be part of the pattern to be matched. In the first two examples, the pattern passed to the regular expression parser is ‘`\.`’. The backslash removes the special meaning from ‘`.`’, so the literal ‘`.`’ matches. In the second two examples, the pattern passed to the regular expression parser has the backslash quoted (e.g., ‘`\\\.`’), which will not match the string, since it does not contain a backslash. If the string in the first examples were anything other than ‘`.`’, say ‘`a`’, the pattern would not match, because the quoted ‘`.`’ in the pattern loses its special meaning of matching any single character.  

Bracket expressions in regular expressions can be sources of errors as well, since characters that are normally special in regular expressions lose their special meanings between brackets. However, you can use bracket expressions to match special pattern characters without quoting them, so they are sometimes useful for this purpose.  

Though it might seem like a strange way to write it, the following pattern will match a ‘`.`’ in the string:   
```bash
[[ . =~ [.] ]]

```
 

The shell performs any word expansions before passing the pattern to the regular expression functions, so you can assume that the shell’s quoting takes precedence. As noted above, the regular expression parser will interpret any unquoted backslashes remaining in the pattern after shell expansion according to its own rules. The intention is to avoid making shell programmers quote things twice as much as possible, so shell quoting should be sufficient to quote special pattern characters where that’s necessary.  

The array variable `BASH_REMATCH` records which parts of the string matched the pattern. The element of `BASH_REMATCH` with index 0 contains the portion of the string matching the entire regular expression. Substrings matched by parenthesized subexpressions within the regular expression are saved in the remaining `BASH_REMATCH` indices. The element of `BASH_REMATCH` with index n is the portion of the string matching the nth parenthesized subexpression.  

Bash sets `BASH_REMATCH` in the global scope; declaring it as a local variable will lead to unexpected results.  

Expressions may be combined using the following operators, listed in decreasing order of precedence:   `( expression )` 

Returns the value of expression. This may be used to override the normal precedence of operators.   `! expression` 

True if expression is false.   `expression1 && expression2` 

True if both expression1 and expression2 are true.   `expression1 || expression2` 

True if either expression1 or expression2 is true.   

The `&&` and `||` operators do not evaluate expression2 if the value of expression1 is sufficient to determine the return value of the entire conditional expression.       

### Grouping Commands ¶

  

Bash provides two ways to group a list of commands to be executed as a unit. When commands are grouped, redirections may be applied to the entire command list. For example, the output of all the commands in the list may be redirected to a single stream.   `()`  
```bash
( list )

```
 

Placing a list of commands between parentheses forces the shell to create a subshell (see Command Execution Environment), and each of the commands in list is executed in that subshell environment. Since the list is executed in a subshell, variable assignments do not remain in effect after the subshell completes.    `{}` ¶  
```bash
{ list; }

```
 

Placing a list of commands between curly braces causes the list to be executed in the current shell environment. No subshell is created. The semicolon (or newline) following list is required.   

In addition to the creation of a subshell, there is a subtle difference between these two constructs due to historical reasons. The braces are reserved words, so they must be separated from the list by `blank`s or other shell metacharacters. The parentheses are operators, and are recognized as separate tokens by the shell even if they are not separated from the list by whitespace.  

The exit status of both of these constructs is the exit status of list.       

### Coprocesses ¶

  

A `coprocess` is a shell command preceded by the `coproc` reserved word. A coprocess is executed asynchronously in a subshell, as if the command had been terminated with the ‘`&`’ control operator, with a two-way pipe established between the executing shell and the coprocess.  

The syntax for a coprocess is:   
```bash
coproc [NAME] command [redirections]

```
 

This creates a coprocess named NAME. command may be either a simple command (see Simple Commands) or a compound command (see Compound Commands). NAME is a shell variable name. If NAME is not supplied, the default name is `COPROC`.  

The recommended form to use for a coprocess is   
```bash
coproc NAME { command; }

```
 

This form is preferred because simple commands result in the coprocess always being named `COPROC`, and it is simpler to use and more complete than the other compound commands.  

There are other forms of coprocesses:   
```bash
coproc NAME compound-command
coproc compound-command
coproc simple-command

```
 

If command is a compound command, NAME is optional. The word following `coproc` determines whether that word is interpreted as a variable name: it is interpreted as NAME if it is not a reserved word that introduces a compound command. If command is a simple command, NAME is not allowed; this is to avoid confusion between NAME and the first word of the simple command.  

When the coprocess is executed, the shell creates an array variable (see Arrays) named NAME in the context of the executing shell. The standard output of command is connected via a pipe to a file descriptor in the executing shell, and that file descriptor is assigned to NAME[0]. The standard input of command is connected via a pipe to a file descriptor in the executing shell, and that file descriptor is assigned to NAME[1]. This pipe is established before any redirections specified by the command (see Redirections). The file descriptors can be utilized as arguments to shell commands and redirections using standard word expansions. Other than those created to execute command and process substitutions, the file descriptors are not available in subshells.  

The process ID of the shell spawned to execute the coprocess is available as the value of the variable `NAME_PID`. The `wait` builtin may be used to wait for the coprocess to terminate.  

Since the coprocess is created as an asynchronous command, the `coproc` command always returns success. The return status of a coprocess is the exit status of command.      

### GNU Parallel ¶

 

There are ways to run commands in parallel that are not built into Bash. GNU Parallel is a tool to do just that.  

GNU Parallel, as its name suggests, can be used to build and run commands in parallel. You may run the same command with different arguments, whether they are filenames, usernames, hostnames, or lines read from files. GNU Parallel provides shorthand references to many of the most common operations (input lines, various portions of the input line, different ways to specify the input source, and so on). Parallel can replace `xargs` or feed commands from its input sources to several different instances of Bash.  

For a complete description, refer to the GNU Parallel documentation, which is available at https://www.gnu.org/software/parallel/parallel_tutorial.html.       

## Shell Functions ¶

   

Shell functions are a way to group commands for later execution using a single name for the group. They are executed just like a "regular" simple command. When the name of a shell function is used as a simple command name, the shell executes the list of commands associated with that function name. Shell functions are executed in the current shell context; there is no new process created to interpret them.  

Functions are declared using this syntax:   
```bash
fname () compound-command [ redirections ]

```
 

or   
```bash
function fname [()] compound-command [ redirections ]

```
 

This defines a shell function named fname. The reserved word `function` is optional. If the `function` reserved word is supplied, the parentheses are optional. The body of the function is the compound command compound-command (see Compound Commands). That command is usually a list enclosed between { and }, but may be any compound command listed above. If the `function` reserved word is used, but the parentheses are not supplied, the braces are recommended. When the shell is in POSIX mode (see Bash and POSIX), fname must be a valid shell name and may not be the same as one of the special builtins (see Special Builtins). When not in POSIX mode, a function name can be any unquoted shell word that does not contain ‘`$`’.  

Any redirections (see Redirections) associated with the shell function are performed when the function is executed. Function definitions are deleted using the `-f` option to the `unset` builtin (see Bourne Shell Builtins).  

The exit status of a function definition is zero unless a syntax error occurs or a readonly function with the same name already exists. When executed, the exit status of a function is the exit status of the last command executed in the body.  

Note that for historical reasons, in the most common usage the curly braces that surround the body of the function must be separated from the body by `blank`s or newlines. This is because the braces are reserved words and are only recognized as such when they are separated from the command list by whitespace or another shell metacharacter. When using the braces, the list must be terminated by a semicolon, a ‘`&`’, or a newline.  

compound-command is executed whenever fname is specified as the name of a simple command. Functions are executed in the context of the calling shell; there is no new process created to interpret them (contrast this with the execution of a shell script).  

When a function is executed, the arguments to the function become the positional parameters during its execution (see Positional Parameters). The special parameter ‘`#`’ that expands to the number of positional parameters is updated to reflect the new set of positional parameters. Special parameter `0` is unchanged. The first element of the `FUNCNAME` variable is set to the name of the function while the function is executing.  

All other aspects of the shell execution environment are identical between a function and its caller with these exceptions: the `DEBUG` and `RETURN` traps are not inherited unless the function has been given the `trace` attribute using the `declare` builtin or the `-o functrace` option has been enabled with the `set` builtin, (in which case all functions inherit the `DEBUG` and `RETURN` traps), and the `ERR` trap is not inherited unless the `-o errtrace` shell option has been enabled. See Bourne Shell Builtins, for the description of the `trap` builtin.  

The `FUNCNEST` variable, if set to a numeric value greater than 0, defines a maximum function nesting level. Function invocations that exceed the limit cause the entire command to abort.  

If the builtin command `return` is executed in a function, the function completes and execution resumes with the next command after the function call. Any command associated with the `RETURN` trap is executed before execution resumes. When a function completes, the values of the positional parameters and the special parameter ‘`#`’ are restored to the values they had prior to the function’s execution. If `return` is supplied a numeric argument, that is the function’s return status; otherwise the function’s return status is the exit status of the last command executed before the `return`.  

Variables local to the function are declared with the `local` builtin (local variables). Ordinarily, variables and their values are shared between a function and its caller. These variables are visible only to the function and the commands it invokes. This is particularly important when a shell function calls other functions.  

In the following description, the current scope is a currently- executing function. Previous scopes consist of that function’s caller and so on, back to the "global" scope, where the shell is not executing any shell function. A local variable at the current local scope is a variable declared using the `local` or `declare` builtins in the function that is currently executing.  

Local variables "shadow" variables with the same name declared at previous scopes. For instance, a local variable declared in a function hides variables with the same name declared at previous scopes, including global variables: references and assignments refer to the local variable, leaving the variables at previous scopes unmodified. When the function returns, the global variable is once again visible.  

The shell uses dynamic scoping to control a variable’s visibility within functions. With dynamic scoping, visible variables and their values are a result of the sequence of function calls that caused execution to reach the current function. The value of a variable that a function sees depends on its value within its caller, if any, whether that caller is the global scope or another shell function. This is also the value that a local variable declaration shadows, and the value that is restored when the function returns.  

For example, if a variable `var` is declared as local in function `func1`, and `func1` calls another function `func2`, references to `var` made from within `func2` resolve to the local variable `var` from `func1`, shadowing any global variable named `var`.  

The following script demonstrates this behavior. When executed, the script displays   
```bash
In func2, var = func1 local

```
  
```bash
func1()
{
    local var='func1 local'
    func2
}

func2()
{
    echo "In func2, var = $var"
}

var=global
func1

```
 

The `unset` builtin also acts using the same dynamic scope: if a variable is local to the current scope, `unset` unsets it; otherwise the unset will refer to the variable found in any calling scope as described above. If a variable at the current local scope is unset, it remains so (appearing as unset) until it is reset in that scope or until the function returns. Once the function returns, any instance of the variable at a previous scope becomes visible. If the unset acts on a variable at a previous scope, any instance of a variable with that name that had been shadowed becomes visible (see below how the `localvar_unset` shell option changes this behavior).  

The `-f` option to the `declare` (`typeset`) builtin command (see Bash Builtin Commands) lists function names and definitions. The `-F` option to `declare` or `typeset` lists the function names only (and optionally the source file and line number, if the `extdebug` shell option is enabled). Functions may be exported so that child shell processes (those created when executing a separate shell invocation) automatically have them defined with the `-f` option to the `export` builtin (see Bourne Shell Builtins). The `-f` option to the `unset` builtin (see Bourne Shell Builtins) deletes a function definition.  

Functions may be recursive. The `FUNCNEST` variable may be used to limit the depth of the function call stack and restrict the number of function invocations. By default, Bash places no limit on the number of recursive calls.      

## Shell Parameters ¶

    

A parameter is an entity that stores values. It can be a `name`, a number, or one of the special characters listed below. A variable is a parameter denoted by a `name`. A variable has a `value` and zero or more `attributes`. Attributes are assigned using the `declare` builtin command (see the description of the `declare` builtin in Bash Builtin Commands). The `export` and `readonly` builtins assign specific attributes.  

A parameter is set if it has been assigned a value. The null string is a valid value. Once a variable is set, it may be unset only by using the `unset` builtin command.  

A variable is assigned to using a statement of the form  
```bash
name=[value]

```
 

If value is not given, the variable is assigned the null string. All values undergo tilde expansion, parameter and variable expansion, command substitution, arithmetic expansion, and quote removal (see Shell Parameter Expansion). If the variable has its `integer` attribute set, then value is evaluated as an arithmetic expression even if the `$((…))` expansion is not used (see Arithmetic Expansion). Word splitting and filename expansion are not performed. Assignment statements may also appear as arguments to the `alias`, `declare`, `typeset`, `export`, `readonly`, and `local` builtin commands (declaration commands). When in POSIX mode (see Bash and POSIX), these builtins may appear in a command after one or more instances of the `command` builtin and retain these assignment statement properties. For example,  
```bash
command export var=value

```
 

In the context where an assignment statement is assigning a value to a shell variable or array index (see Arrays), the ‘`+=`’ operator appends to or adds to the variable’s previous value. This includes arguments to declaration commands such as `declare` that accept assignment statements. When ‘`+=`’ is applied to a variable for which the `integer` attribute has been set, the variable’s current value and value are each evaluated as arithmetic expressions, and the sum of the results is assigned as the variable’s value. The current value is usually an integer constant, but may be an expression. When ‘`+=`’ is applied to an array variable using compound assignment (see Arrays), the variable’s value is not unset (as it is when using ‘`=`’), and new values are appended to the array beginning at one greater than the array’s maximum index (for indexed arrays), or added as additional key-value pairs in an associative array. When applied to a string-valued variable, value is expanded and appended to the variable’s value.  

A variable can be assigned the `nameref` attribute using the `-n` option to the `declare` or `local` builtin commands (see Bash Builtin Commands) to create a nameref, or a reference to another variable. This allows variables to be manipulated indirectly. Whenever the nameref variable is referenced, assigned to, unset, or has its attributes modified (other than using or changing the nameref attribute itself), the operation is actually performed on the variable specified by the nameref variable’s value. A nameref is commonly used within shell functions to refer to a variable whose name is passed as an argument to the function. For instance, if a variable name is passed to a shell function as its first argument, running  
```bash
declare -n ref=$1

```
 

inside the function creates a local nameref variable `ref` whose value is the variable name passed as the first argument. References and assignments to `ref`, and changes to its attributes, are treated as references, assignments, and attribute modifications to the variable whose name was passed as `$1`.  

If the control variable in a `for` loop has the nameref attribute, the list of words can be a list of shell variables, and a name reference is established for each word in the list, in turn, when the loop is executed. Array variables cannot be given the nameref attribute. However, nameref variables can reference array variables and subscripted array variables. Namerefs can be unset using the `-n` option to the `unset` builtin (see Bourne Shell Builtins). Otherwise, if `unset` is executed with the name of a nameref variable as an argument, the variable referenced by the nameref variable is unset.  

When the shell starts, it reads its environment and creates a shell variable from each environment variable that has a valid name, as described below (see Environment).   
- Positional Parameters 
- Special Parameters     

### Positional Parameters ¶

  

A positional parameter is a parameter denoted by one or more digits, other than the single digit `0`. Positional parameters are assigned from the shell’s arguments when it is invoked, and may be reassigned using the `set` builtin command. Positional parameter `N` may be referenced as `${N}`, or as `$N` when `N` consists of a single digit. Positional parameters may not be assigned to with assignment statements. The `set` and `shift` builtins are used to set and unset them (see Shell Builtin Commands). The positional parameters are temporarily replaced when a shell function is executed (see Shell Functions).  

When a positional parameter consisting of more than a single digit is expanded, it must be enclosed in braces. Without braces, a digit following ‘`$`’ can only refer to one of the first nine positional parameters ($1\-$9) or the special parameter $0 (see below).      

### Special Parameters ¶

  

The shell treats several parameters specially. These parameters may only be referenced; assignment to them is not allowed. Special parameters are denoted by one of the following characters.   `*` ¶  

($*) Expands to the positional parameters, starting from one. When the expansion is not within double quotes, each positional parameter expands to a separate word. In contexts where word expansions are performed, those words are subject to further word splitting and filename expansion. When the expansion occurs within double quotes, it expands to a single word with the value of each parameter separated by the first character of the `IFS` variable. That is, `"$*"` is equivalent to `"$1c$2c…"`, where c is the first character of the value of the `IFS` variable. If `IFS` is unset, the parameters are separated by spaces. If `IFS` is null, the parameters are joined without intervening separators.   `@` ¶  

($@) Expands to the positional parameters, starting from one. In contexts where word splitting is performed, this expands each positional parameter to a separate word; if not within double quotes, these words are subject to word splitting. In contexts where word splitting is not performed, such as the value portion of an assignment statement, this expands to a single word with each positional parameter separated by a space. When the expansion occurs within double quotes, and word splitting is performed, each parameter expands to a separate word. That is, `"$@"` is equivalent to `"$1" "$2" …`. If the double-quoted expansion occurs within a word, the expansion of the first parameter is joined with the expansion of the beginning part of the original word, and the expansion of the last parameter is joined with the expansion of the last part of the original word. When there are no positional parameters, `"$@"` and `$@` expand to nothing (i.e., they are removed).   `#` ¶  

($#) Expands to the number of positional parameters in decimal.   `?` ¶  

($?) Expands to the exit status of the most recently executed command.   `-` ¶  

($-, a hyphen.) Expands to the current option flags as specified upon invocation, by the `set` builtin command, or those set by the shell itself (such as the `-i` option).   `$` ¶  

($$) Expands to the process ID of the shell. In a subshell, it expands to the process ID of the invoking shell, not the subshell.   `!` ¶  

($!) Expands to the process ID of the job most recently placed into the background, whether executed as an asynchronous command or using the `bg` builtin (see Job Control Builtins).   `0` ¶  

($0) Expands to the name of the shell or shell script. This is set at shell initialization. If Bash is invoked with a file of commands (see Shell Scripts), `$0` is set to the name of that file. If Bash is started with the `-c` option (see Invoking Bash), then `$0` is set to the first argument after the string to be executed, if one is present. Otherwise, it is set to the filename used to invoke Bash, as given by argument zero.        

## Shell Expansions ¶

  

Expansion is performed on the command line after it has been split into `token`s. Bash performs these expansions:   
- brace expansion 
- tilde expansion 
- parameter and variable expansion 
- command substitution 
- arithmetic expansion 
- word splitting 
- filename expansion 
- quote removal  

The order of expansions is: brace expansion; tilde expansion, parameter and variable expansion, arithmetic expansion, and command substitution (done in a left-to-right fashion); word splitting; filename expansion; and quote removal.  

On systems that can support it, there is an additional expansion available: process substitution. This is performed at the same time as tilde, parameter, variable, and arithmetic expansion and command substitution.  

Quote removal is always performed last. It removes quote characters present in the original word, not ones resulting from one of the other expansions, unless they have been quoted themselves. See Quote Removal for more details.  

Only brace expansion, word splitting, and filename expansion can increase the number of words of the expansion; other expansions expand a single word to a single word. The only exceptions to this are the expansions of `"$@"` and `$*` (see Special Parameters), and `"${name[@]}"` and `${name[*]}` (see Arrays).   
- Brace Expansion 
- Tilde Expansion 
- Shell Parameter Expansion 
- Command Substitution 
- Arithmetic Expansion 
- Process Substitution 
- Word Splitting 
- Filename Expansion 
- Quote Removal     

### Brace Expansion ¶

   

Brace expansion is a mechanism to generate arbitrary strings sharing a common prefix and suffix, either of which can be empty. This mechanism is similar to filename expansion (see Filename Expansion), but the filenames generated need not exist. Patterns to be brace expanded are formed from an optional preamble, followed by either a series of comma-separated strings or a sequence expression between a pair of braces, followed by an optional postscript. The preamble is prefixed to each string contained within the braces, and the postscript is then appended to each resulting string, expanding left to right.  

Brace expansions may be nested. The results of each expanded string are not sorted; brace expansion preserves left to right order. For example,  
```bash
bash$ echo a{d,c,b}e
ade ace abe

```
 

A sequence expression takes the form `x..y[..incr]`, where x and y are either integers or letters, and incr, an optional increment, is an integer. When integers are supplied, the expression expands to each number between x and y, inclusive. If either x or y begins with a zero, each generated term will contain the same number of digits, zero-padding where necessary. When letters are supplied, the expression expands to each character lexicographically between x and y, inclusive, using the C locale. Note that both x and y must be of the same type (integer or letter). When the increment is supplied, it is used as the difference between each term. The default increment is 1 or -1 as appropriate.  

Brace expansion is performed before any other expansions, and any characters special to other expansions are preserved in the result. It is strictly textual. Bash does not apply any syntactic interpretation to the context of the expansion or the text between the braces.  

A correctly-formed brace expansion must contain unquoted opening and closing braces, and at least one unquoted comma or a valid sequence expression. Any incorrectly formed brace expansion is left unchanged.  

A ‘`{`’ or ‘`,`’ may be quoted with a backslash to prevent its being considered part of a brace expression. To avoid conflicts with parameter expansion, the string ‘`${`’ is not considered eligible for brace expansion, and inhibits brace expansion until the closing ‘`}`’.  

This construct is typically used as shorthand when the common prefix of the strings to be generated is longer than in the above example:  
```bash
mkdir /usr/local/src/bash/{old,new,dist,bugs}

```
 

or  
```bash
chown root /usr/{ucb/{ex,edit},lib/{ex?.?*,how_ex}}

```
 

Brace expansion introduces a slight incompatibility with historical versions of `sh`. `sh` does not treat opening or closing braces specially when they appear as part of a word, and preserves them in the output. Bash removes braces from words as a consequence of brace expansion. For example, a word entered to `sh` as ‘`file{1,2}`’ appears identically in the output. Bash outputs that word as ‘`file1 file2`’ after brace expansion. Start Bash with the `+B` option or disable brace expansion with the `+B` option to the `set` command (see Shell Builtin Commands) for strict `sh` compatibility.      

### Tilde Expansion ¶

   

If a word begins with an unquoted tilde character (‘`~`’), all of the characters up to the first unquoted slash (or all characters, if there is no unquoted slash) are considered a tilde-prefix. If none of the characters in the tilde-prefix are quoted, the characters in the tilde-prefix following the tilde are treated as a possible login name. If this login name is the null string, the tilde is replaced with the value of the `HOME` shell variable. If `HOME` is unset, the tilde expands to the home directory of the user executing the shell instead. Otherwise, the tilde-prefix is replaced with the home directory associated with the specified login name.  

If the tilde-prefix is ‘`~+`’, the value of the shell variable `PWD` replaces the tilde-prefix. If the tilde-prefix is ‘`~-`’, the shell substitutes the value of the shell variable `OLDPWD`, if it is set.  

If the characters following the tilde in the tilde-prefix consist of a number N, optionally prefixed by a ‘`+`’ or a ‘`-`’, the tilde-prefix is replaced with the corresponding element from the directory stack, as it would be displayed by the `dirs` builtin invoked with the characters following tilde in the tilde-prefix as an argument (see The Directory Stack). If the tilde-prefix, sans the tilde, consists of a number without a leading ‘`+`’ or ‘`-`’, tilde expansion assumes ‘`+`’.  

The results of tilde expansion are treated as if they were quoted, so the replacement is not subject to word splitting and filename expansion.  

If the login name is invalid, or the tilde expansion fails, the tilde-prefix is left unchanged.  

Bash checks each variable assignment for unquoted tilde-prefixes immediately following a ‘`:`’ or the first ‘`=`’, and performs tilde expansion in these cases. Consequently, one may use filenames with tildes in assignments to `PATH`, `MAILPATH`, and `CDPATH`, and the shell assigns the expanded value.  

The following table shows how Bash treats unquoted tilde-prefixes:   `~` 

The value of `$HOME`.  `~/foo` 

`$HOME/foo`   `~fred/foo` 

The directory or file `foo` in the home directory of the user `fred`.   `~+/foo` 

`$PWD/foo`   `~-/foo` 

`${OLDPWD-'~-'}/foo`   `~N` 

The string that would be displayed by ‘`dirs +N`’.   `~+N` 

The string that would be displayed by ‘`dirs +N`’.   `~-N` 

The string that would be displayed by ‘`dirs -N`’.   

Bash also performs tilde expansion on words satisfying the conditions of variable assignments (see Shell Parameters) when they appear as arguments to simple commands. Bash does not do this, except for the declaration commands listed above, when in POSIX mode.      

### Shell Parameter Expansion ¶

   

The ‘`$`’ character introduces parameter expansion, command substitution, or arithmetic expansion. The parameter name or symbol to be expanded may be enclosed in braces, which are optional but serve to protect the variable to be expanded from characters immediately following it which could be interpreted as part of the name. For example, if the first positional parameter has the value ‘`a`’, then `${11}` expands to the value of the eleventh positional parameter, while `$11` expands to ‘`a1`’.  

When braces are used, the matching ending brace is the first ‘`}`’ not escaped by a backslash or within a quoted string, and not within an embedded arithmetic expansion, command substitution, or parameter expansion.  

The basic form of parameter expansion is ${parameter}, which substitutes the value of parameter. The parameter is a shell parameter as described above (see Shell Parameters) or an array reference (see Arrays). The braces are required when parameter is a positional parameter with more than one digit, or when parameter is followed by a character that is not to be interpreted as part of its name.  

If the first character of parameter is an exclamation point (!), and parameter is not a nameref, it introduces a level of indirection. Bash uses the value formed by expanding the rest of parameter as the new parameter; this new parameter is then expanded and that value is used in the rest of the expansion, rather than the expansion of the original parameter. This is known as `indirect expansion`. The value is subject to tilde expansion, parameter expansion, command substitution, and arithmetic expansion. If parameter is a nameref, this expands to the name of the variable referenced by parameter instead of performing the complete indirect expansion, for compatibility. The exceptions to this are the expansions of ${!prefix*} and ${!name[@]} described below. The exclamation point must immediately follow the left brace in order to introduce indirection.  

In each of the cases below, word is subject to tilde expansion, parameter expansion, command substitution, and arithmetic expansion.  

When not performing substring expansion, using the forms described below (e.g., ‘`:-`’), Bash tests for a parameter that is unset or null. Omitting the colon results in a test only for a parameter that is unset. Put another way, if the colon is included, the operator tests for both parameter’s existence and that its value is not null; if the colon is omitted, the operator tests only for existence.   `${parameter:−word}` 

If parameter is unset or null, the expansion of word is substituted. Otherwise, the value of parameter is substituted.   
```bash
$ v=123
$ echo ${v-unset}
123
$ echo ${v:-unset-or-null}
123
$ unset v
$ echo ${v-unset}
unset
$ v=
$ echo ${v-unset}

$ echo ${v:-unset-or-null}
unset-or-null

```
  `${parameter:=word}` 

If parameter is unset or null, the expansion of word is assigned to parameter, and the result of the expansion is the final value of parameter. Positional parameters and special parameters may not be assigned in this way.   
```bash
$ unset var
$ : ${var=DEFAULT}
$ echo $var
DEFAULT
$ var=
$ : ${var=DEFAULT}
$ echo $var

$ var=
$ : ${var:=DEFAULT}
$ echo $var
DEFAULT
$ unset var
$ : ${var:=DEFAULT}
$ echo $var
DEFAULT

```
  `${parameter:?word}` 

If parameter is null or unset, the shell writes the expansion of word (or a message to that effect if word is not present) to the standard error and, if it is not interactive, exits with a non-zero status. An interactive shell does not exit, but does not execute the command associated with the expansion. Otherwise, the value of parameter is substituted.   
```bash
$ var=
$ : ${var:?var is unset or null}
bash: var: var is unset or null
$ echo ${var?var is unset}

$ unset var
$ : ${var?var is unset}
bash: var: var is unset
$ : ${var:?var is unset or null}
bash: var: var is unset or null
$ var=123
$ echo ${var:?var is unset or null}
123

```
  `${parameter:+word}` 

If parameter is null or unset, nothing is substituted, otherwise the expansion of word is substituted. The value of parameter is not used.   
```bash
$ var=123
$ echo ${var:+var is set and not null}
var is set and not null
$ echo ${var+var is set}
var is set
$ var=
$ echo ${var:+var is set and not null}

$ echo ${var+var is set}
var is set
$ unset var
$ echo ${var+var is set}

$ echo ${var:+var is set and not null}

$ 

```
  `${parameter:offset}` `${parameter:offset:length}` 

This is referred to as Substring Expansion. It expands to up to length characters of the value of parameter starting at the character specified by offset. If parameter is ‘`@`’ or ‘`*`’, an indexed array subscripted by ‘`@`’ or ‘`*`’, or an associative array name, the results differ as described below. If :length is omitted (the first form above), this expands to the substring of the value of parameter starting at the character specified by offset and extending to the end of the value. If offset is omitted, it is treated as 0. If length is omitted, but the colon after offset is present, it is treated as 0. length and offset are arithmetic expressions (see Shell Arithmetic).  

If offset evaluates to a number less than zero, the value is used as an offset in characters from the end of the value of parameter. If length evaluates to a number less than zero, it is interpreted as an offset in characters from the end of the value of parameter rather than a number of characters, and the expansion is the characters between offset and that result.  

Note that a negative offset must be separated from the colon by at least one space to avoid being confused with the ‘`:-`’ expansion.  

Here are some examples illustrating substring expansion on parameters and subscripted arrays:  
```bash
$ string=01234567890abcdefgh
$ echo ${string:7}
7890abcdefgh
$ echo ${string:7:0}

$ echo ${string:7:2}
78
$ echo ${string:7:-2}
7890abcdef
$ echo ${string: -7}
bcdefgh
$ echo ${string: -7:0}

$ echo ${string: -7:2}
bc
$ echo ${string: -7:-2}
bcdef
$ set -- 01234567890abcdefgh
$ echo ${1:7}
7890abcdefgh
$ echo ${1:7:0}

$ echo ${1:7:2}
78
$ echo ${1:7:-2}
7890abcdef
$ echo ${1: -7}
bcdefgh
$ echo ${1: -7:0}

$ echo ${1: -7:2}
bc
$ echo ${1: -7:-2}
bcdef
$ array[0]=01234567890abcdefgh
$ echo ${array[0]:7}
7890abcdefgh
$ echo ${array[0]:7:0}

$ echo ${array[0]:7:2}
78
$ echo ${array[0]:7:-2}
7890abcdef
$ echo ${array[0]: -7}
bcdefgh
$ echo ${array[0]: -7:0}

$ echo ${array[0]: -7:2}
bc
$ echo ${array[0]: -7:-2}
bcdef

```
 

If parameter is ‘`@`’ or ‘`*`’, the result is length positional parameters beginning at offset. A negative offset is taken relative to one greater than the greatest positional parameter, so an offset of -1 evaluates to the last positional parameter (or 0 if there are no positional parameters). It is an expansion error if length evaluates to a number less than zero.  

The following examples illustrate substring expansion using positional parameters:  
```bash
$ set -- 1 2 3 4 5 6 7 8 9 0 a b c d e f g h
$ echo ${@:7}
7 8 9 0 a b c d e f g h
$ echo ${@:7:0}

$ echo ${@:7:2}
7 8
$ echo ${@:7:-2}
bash: -2: substring expression < 0
$ echo ${@: -7:2}
b c
$ echo ${@:0}
./bash 1 2 3 4 5 6 7 8 9 0 a b c d e f g h
$ echo ${@:0:2}
./bash 1
$ echo ${@: -7:0}

```
 

If parameter is an indexed array name subscripted by ‘`@`’ or ‘`*`’, the result is the length members of the array beginning with `${parameter[offset]}`. A negative offset is taken relative to one greater than the maximum index of the specified array. It is an expansion error if length evaluates to a number less than zero.  

These examples show how you can use substring expansion with indexed arrays:  
```bash
$ array=(0 1 2 3 4 5 6 7 8 9 0 a b c d e f g h)
$ echo ${array[@]:7}
7 8 9 0 a b c d e f g h
$ echo ${array[@]:7:2}
7 8
$ echo ${array[@]: -7:2}
b c
$ echo ${array[@]: -7:-2}
bash: -2: substring expression < 0
$ echo ${array[@]:0}
0 1 2 3 4 5 6 7 8 9 0 a b c d e f g h
$ echo ${array[@]:0:2}
0 1
$ echo ${array[@]: -7:0}

```
 

Substring expansion applied to an associative array produces undefined results.  

Substring indexing is zero-based unless the positional parameters are used, in which case the indexing starts at 1 by default. If offset is 0, and the positional parameters are used, `$0` is prefixed to the list.   `${!prefix*}` `${!prefix@}` 

Expands to the names of variables whose names begin with prefix, separated by the first character of the `IFS` special variable. When ‘`@`’ is used and the expansion appears within double quotes, each variable name expands to a separate word.   `${!name[@]}` `${!name[*]}` 

If name is an array variable, expands to the list of array indices (keys) assigned in name. If name is not an array, expands to 0 if name is set and null otherwise. When ‘`@`’ is used and the expansion appears within double quotes, each key expands to a separate word.   `${#parameter}` 

Substitutes the length in characters of the value of parameter. If parameter is ‘`*`’ or ‘`@`’, the value substituted is the number of positional parameters. If parameter is an array name subscripted by ‘`*`’ or ‘`@`’, the value substituted is the number of elements in the array. If parameter is an indexed array name subscripted by a negative number, that number is interpreted as relative to one greater than the maximum index of parameter, so negative indices count back from the end of the array, and an index of -1 references the last element.   `${parameter#word}` `${parameter##word}` 

The word is expanded to produce a pattern and matched against the expanded value of parameter according to the rules described below (see Pattern Matching). If the pattern matches the beginning of the expanded value of parameter, then the result of the expansion is the expanded value of parameter with the shortest matching pattern (the ‘`#`’ case) or the longest matching pattern (the ‘`##`’ case) deleted. If parameter is ‘`@`’ or ‘`*`’, the pattern removal operation is applied to each positional parameter in turn, and the expansion is the resultant list. If parameter is an array variable subscripted with ‘`@`’ or ‘`*`’, the pattern removal operation is applied to each member of the array in turn, and the expansion is the resultant list.   `${parameter%word}` `${parameter%%word}` 

The word is expanded to produce a pattern and matched against the expanded value of parameter according to the rules described below (see Pattern Matching). If the pattern matches a trailing portion of the expanded value of parameter, then the result of the expansion is the value of parameter with the shortest matching pattern (the ‘`%`’ case) or the longest matching pattern (the ‘`%%`’ case) deleted. If parameter is ‘`@`’ or ‘`*`’, the pattern removal operation is applied to each positional parameter in turn, and the expansion is the resultant list. If parameter is an array variable subscripted with ‘`@`’ or ‘`*`’, the pattern removal operation is applied to each member of the array in turn, and the expansion is the resultant list.   `${parameter/pattern/string}` `${parameter//pattern/string}` `${parameter/#pattern/string}` `${parameter/%pattern/string}` 

The pattern is expanded to produce a pattern and matched against the expanded value of parameter as described below (see Pattern Matching). The longest match of pattern in the expanded value is replaced with string. string undergoes tilde expansion, parameter and variable expansion, arithmetic expansion, command and process substitution, and quote removal.  

In the first form above, only the first match is replaced. If there are two slashes separating parameter and pattern (the second form above), all matches of pattern are replaced with string. If pattern is preceded by ‘`#`’ (the third form above), it must match at the beginning of the expanded value of parameter. If pattern is preceded by ‘`%`’ (the fourth form above), it must match at the end of the expanded value of parameter.  

If the expansion of string is null, matches of pattern are deleted and the ‘`/`’ following pattern may be omitted.  

If the `patsub_replacement` shell option is enabled using `shopt` (see The Shopt Builtin), any unquoted instances of ‘`&`’ in string are replaced with the matching portion of pattern. This is intended to duplicate a common `sed` idiom.  

Quoting any part of string inhibits replacement in the expansion of the quoted portion, including replacement strings stored in shell variables. Backslash escapes ‘`&`’ in string; the backslash is removed in order to permit a literal ‘`&`’ in the replacement string. Users should take care if string is double-quoted to avoid unwanted interactions between the backslash and double-quoting, since backslash has special meaning within double quotes. Pattern substitution performs the check for unquoted ‘`&`’ after expanding string, so users should ensure to properly quote any occurrences of ‘`&`’ they want to be taken literally in the replacement and ensure any instances of ‘`&`’ they want to be replaced are unquoted.  

For instance,   
```bash
var=abcdef
rep='& '
echo ${var/abc/& }
echo "${var/abc/& }"
echo ${var/abc/$rep}
echo "${var/abc/$rep}"

```
 

will display four lines of "abc def", while   
```bash
var=abcdef
rep='& '
echo ${var/abc/\& }
echo "${var/abc/\& }"
echo ${var/abc/"& "}
echo ${var/abc/"$rep"}

```
 

will display four lines of "& def". Like the pattern removal operators, double quotes surrounding the replacement string quote the expanded characters, while double quotes enclosing the entire parameter substitution do not, since the expansion is performed in a context that doesn’t take any enclosing double quotes into account.  

Since backslash can escape ‘`&`’, it can also escape a backslash in the replacement string. This means that ‘`\\`’ will insert a literal backslash into the replacement, so these two `echo` commands   
```bash
var=abcdef
rep='\\&xyz'
echo ${var/abc/\\&xyz}
echo ${var/abc/$rep}

```
 

will both output ‘`\abcxyzdef`’.  

It should rarely be necessary to enclose only string in double quotes.  

If the `nocasematch` shell option (see the description of `shopt` in The Shopt Builtin) is enabled, the match is performed without regard to the case of alphabetic characters.  

If parameter is ‘`@`’ or ‘`*`’, the substitution operation is applied to each positional parameter in turn, and the expansion is the resultant list. If parameter is an array variable subscripted with ‘`@`’ or ‘`*`’, the substitution operation is applied to each member of the array in turn, and the expansion is the resultant list.   `${parameter^pattern}` `${parameter^^pattern}` `${parameter,pattern}` `${parameter,,pattern}` 

This expansion modifies the case of alphabetic characters in parameter. First, the pattern is expanded to produce a pattern as described below in Pattern Matching.  

`Bash` then examines characters in the expanded value of parameter against pattern as described below. If a character matches the pattern, its case is converted. The pattern should not attempt to match more than one character.  

Using ‘`^`’ converts lowercase letters matching pattern to uppercase; ‘`,`’ converts matching uppercase letters to lowercase. The ‘`^`’ and ‘`,`’ variants examine the first character in the expanded value and convert its case if it matches pattern; the ‘`^^`’ and ‘`,,`’ variants examine all characters in the expanded value and convert each one that matches pattern. If pattern is omitted, it is treated like a ‘`?`’, which matches every character.  

If parameter is ‘`@`’ or ‘`*`’, the case modification operation is applied to each positional parameter in turn, and the expansion is the resultant list. If parameter is an array variable subscripted with ‘`@`’ or ‘`*`’, the case modification operation is applied to each member of the array in turn, and the expansion is the resultant list.   `${parameter@operator}` 

The expansion is either a transformation of the value of parameter or information about parameter itself, depending on the value of operator. Each operator is a single letter:   `U` 

The expansion is a string that is the value of parameter with lowercase alphabetic characters converted to uppercase.  `u` 

The expansion is a string that is the value of parameter with the first character converted to uppercase, if it is alphabetic.  `L` 

The expansion is a string that is the value of parameter with uppercase alphabetic characters converted to lowercase.  `Q` 

The expansion is a string that is the value of parameter quoted in a format that can be reused as input.  `E` 

The expansion is a string that is the value of parameter with backslash escape sequences expanded as with the `$'…'` quoting mechanism.  `P` 

The expansion is a string that is the result of expanding the value of parameter as if it were a prompt string (see Controlling the Prompt).  `A` 

The expansion is a string in the form of an assignment statement or `declare` command that, if evaluated, recreates parameter with its attributes and value.  `K` 

Produces a possibly-quoted version of the value of parameter, except that it prints the values of indexed and associative arrays as a sequence of quoted key-value pairs (see Arrays). The keys and values are quoted in a format that can be reused as input.  `a` 

The expansion is a string consisting of flag values representing parameter’s attributes.  `k` 

Like the ‘`K`’ transformation, but expands the keys and values of indexed and associative arrays to separate words after word splitting.   

If parameter is ‘`@`’ or ‘`*`’, the operation is applied to each positional parameter in turn, and the expansion is the resultant list. If parameter is an array variable subscripted with ‘`@`’ or ‘`*`’, the operation is applied to each member of the array in turn, and the expansion is the resultant list.  

The result of the expansion is subject to word splitting and filename expansion as described below.       

### Command Substitution ¶

  

Command substitution allows the output of a command to replace the command itself. The standard form of command substitution occurs when a command is enclosed as follows:  
```bash
$(command)

```
 

or (deprecated)  
```bash
`command`.

```
 

Bash performs command substitution by executing command in a subshell environment and replacing the command substitution with the standard output of the command, with any trailing newlines deleted. Embedded newlines are not deleted, but they may be removed during word splitting. The command substitution `$(cat file)` can be replaced by the equivalent but faster `$(< file)`.  

With the old-style backquote form of substitution, backslash retains its literal meaning except when followed by ‘`$`’, ‘```’, or ‘`\`’. The first backquote not preceded by a backslash terminates the command substitution. When using the `$(command)` form, all characters between the parentheses make up the command; none are treated specially.  

There is an alternate form of command substitution:   
```bash
${c command; }

```
 

which executes command in the current execution environment and captures its output, again with trailing newlines removed.  

The character c following the open brace must be a space, tab, newline, or ‘`|`’, and the close brace must be in a position where a reserved word may appear (i.e., preceded by a command terminator such as semicolon). Bash allows the close brace to be joined to the remaining characters in the word without being followed by a shell metacharacter as a reserved word would usually require.  

Any side effects of command take effect immediately in the current execution environment and persist in the current environment after the command completes (e.g., the `exit` builtin exits the shell).  

This type of command substitution superficially resembles executing an unnamed shell function: local variables are created as when a shell function is executing, and the `return` builtin forces command to complete; however, the rest of the execution environment, including the positional parameters, is shared with the caller.  

If the first character following the open brace is a ‘`|`’, the construct expands to the value of the `REPLY` shell variable after command executes, without removing any trailing newlines, and the standard output of command remains the same as in the calling shell. Bash creates `REPLY` as an initially-unset local variable when command executes, and restores `REPLY` to the value it had before the command substitution after command completes, as with any local variable.  

For example, this construct expands to ‘`12345`’, and leaves the shell variable `X` unchanged in the current execution environment:   
```bash

${ local X=12345 ; echo $X; }

```
 

(not declaring `X` as local would modify its value in the current environment, as with normal shell function execution), while this construct does not require any output to expand to ‘`12345`’:   
```bash
${| REPLY=12345; }

```
 

and restores `REPLY` to the value it had before the command substitution.  

Command substitutions may be nested. To nest when using the backquoted form, escape the inner backquotes with backslashes.  

If the substitution appears within double quotes, Bash does not perform word splitting and filename expansion on the results.      

### Arithmetic Expansion ¶

   

Arithmetic expansion evaluates an arithmetic expression and substitutes the result. The format for arithmetic expansion is:   
```bash
$(( expression ))

```
 

The expression undergoes the same expansions as if it were within double quotes, but unescaped double quote characters in expression are not treated specially and are removed. All tokens in the expression undergo parameter and variable expansion, command substitution, and quote removal. The result is treated as the arithmetic expression to be evaluated. Since the way Bash handles double quotes can potentially result in empty strings, arithmetic expansion treats those as expressions that evaluate to 0. Arithmetic expansions may be nested.  

The evaluation is performed according to the rules listed below (see Shell Arithmetic). If the expression is invalid, Bash prints a message indicating failure to the standard error, does not perform the substitution, and does not execute the command associated with the expansion.      

### Process Substitution ¶

  

Process substitution allows a process’s input or output to be referred to using a filename. It takes the form of  
```bash
<(list)

```
 

or  
```bash
>(list)

```
 

The process list is run asynchronously, and its input or output appears as a filename. This filename is passed as an argument to the current command as the result of the expansion.  

If the `>(list)` form is used, writing to the file provides input for list. If the `<(list)` form is used, reading the file obtains the output of list. Note that no space may appear between the `<` or `>` and the left parenthesis, otherwise the construct would be interpreted as a redirection.  

Process substitution is supported on systems that support named pipes (FIFOs) or the `/dev/fd` method of naming open files.  

When available, process substitution is performed simultaneously with parameter and variable expansion, command substitution, and arithmetic expansion.      

### Word Splitting ¶

  

The shell scans the results of parameter expansion, command substitution, and arithmetic expansion that did not occur within double quotes for word splitting. Words that were not expanded are not split.  

The shell treats each character of `$IFS` as a delimiter, and splits the results of the other expansions into fields using these characters as field terminators.  

An IFS whitespace character is whitespace as defined above (see Definitions) that appears in the value of `IFS`. Space, tab, and newline are always considered IFS whitespace, even if they don’t appear in the locale’s `space` category.  

If `IFS` is unset, word splitting behaves as if its value were `<space><tab><newline>`, and treats these characters as IFS whitespace. If the value of `IFS` is null, no word splitting occurs, but implicit null arguments (see below) are still removed.  

Word splitting begins by removing sequences of IFS whitespace characters from the beginning and end of the results of the previous expansions, then splits the remaining words.  

If the value of `IFS` consists solely of IFS whitespace, any sequence of IFS whitespace characters delimits a field, so a field consists of characters that are not unquoted IFS whitespace, and null fields result only from quoting.  

If `IFS` contains a non-whitespace character, then any character in the value of `IFS` that is not IFS whitespace, along with any adjacent IFS whitespace characters, delimits a field. This means that adjacent non-IFS-whitespace delimiters produce a null field. A sequence of IFS whitespace characters also delimits a field.  

Explicit null arguments (`""` or `''`) are retained and passed to commands as empty strings. Unquoted implicit null arguments, resulting from the expansion of parameters that have no values, are removed. Expanding a parameter with no value within double quotes produces a null field, which is retained and passed to a command as an empty string.  

When a quoted null argument appears as part of a word whose expansion is non-null, word splitting removes the null argument portion, leaving the non-null expansion. That is, the word `-d''` becomes `-d` after word splitting and null argument removal.      

### Filename Expansion ¶

     

After word splitting, unless the `-f` option has been set (see The Set Builtin), Bash scans each word for the characters ‘`*`’, ‘`?`’, and ‘`[`’. If one of these characters appears, and is not quoted, then the word is regarded as a pattern, and replaced with a sorted list of filenames matching the pattern (see Pattern Matching), subject to the value of the `GLOBSORT` shell variable (see Bash Variables).  

If no matching filenames are found, and the shell option `nullglob` is disabled, the word is left unchanged. If the `nullglob` option is set, and no matches are found, the word is removed. If the `failglob` shell option is set, and no matches are found, Bash prints an error message and does not execute the command. If the shell option `nocaseglob` is enabled, the match is performed without regard to the case of alphabetic characters.  

When a pattern is used for filename expansion, the character ‘`.`’ at the start of a filename or immediately following a slash must be matched explicitly, unless the shell option `dotglob` is set. In order to match the filenames `.` and `..`, the pattern must begin with ‘`.`’ (for example, ‘`.?`’), even if `dotglob` is set. If the `globskipdots` shell option is enabled, the filenames `.` and `..` never match, even if the pattern begins with a ‘`.`’. When not matching filenames, the ‘`.`’ character is not treated specially.  

When matching a filename, the slash character must always be matched explicitly by a slash in the pattern, but in other matching contexts it can be matched by a special pattern character as described below (see Pattern Matching).  

See the description of `shopt` in The Shopt Builtin, for a description of the `nocaseglob`, `nullglob`, `globskipdots`, `failglob`, and `dotglob` options.  

The `GLOBIGNORE` shell variable may be used to restrict the set of file names matching a pattern. If `GLOBIGNORE` is set, each matching file name that also matches one of the patterns in `GLOBIGNORE` is removed from the list of matches. If the `nocaseglob` option is set, the matching against the patterns in `GLOBIGNORE` is performed without regard to case. The filenames `.` and `..` are always ignored when `GLOBIGNORE` is set and not null. However, setting `GLOBIGNORE` to a non-null value has the effect of enabling the `dotglob` shell option, so all other filenames beginning with a ‘`.`’ match. To get the old behavior of ignoring filenames beginning with a ‘`.`’, make ‘`.*`’ one of the patterns in `GLOBIGNORE`. The `dotglob` option is disabled when `GLOBIGNORE` is unset. The `GLOBIGNORE` pattern matching honors the setting of the `extglob` shell option.  

The value of the `GLOBSORT` shell variable controls how the results of pathname expansion are sorted, as described below (see Bash Variables).   
- Pattern Matching     

### Pattern Matching ¶

   

Any character that appears in a pattern, other than the special pattern characters described below, matches itself. The NUL character may not occur in a pattern. A backslash escapes the following character; the escaping backslash is discarded when matching. The special pattern characters must be quoted if they are to be matched literally.  

The special pattern characters have the following meanings:  `*` 

Matches any string, including the null string. When the `globstar` shell option is enabled, and ‘`*`’ is used in a filename expansion context, two adjacent ‘`*`’s used as a single pattern match all files and zero or more directories and subdirectories. If followed by a ‘`/`’, two adjacent ‘`*`’s match only directories and subdirectories.  `?` 

Matches any single character.  `[…]` 

Matches any one of the characters enclosed between the brackets. This is known as a bracket expression and matches a single character. A pair of characters separated by a hyphen denotes a range expression; any character that falls between those two characters, inclusive, using the current locale’s collating sequence and character set, matches. If the first character following the ‘`[`’ is a ‘`!`’ or a ‘`^`’ then any character not within the range matches. To match a ‘`−`’, include it as the first or last character in the set. To match a ‘`]`’, include it as the first character in the set.  

The sorting order of characters in range expressions, and the characters included in the range, are determined by the current locale and the values of the `LC_COLLATE` and `LC_ALL` shell variables, if set.  

For example, in the default C locale, ‘`[a-dx-z]`’ is equivalent to ‘`[abcdxyz]`’. Many locales sort characters in dictionary order, and in these locales ‘`[a-dx-z]`’ is typically not equivalent to ‘`[abcdxyz]`’; it might be equivalent to ‘`[aBbCcDdxYyZz]`’, for example. To obtain the traditional interpretation of ranges in bracket expressions, you can force the use of the C locale by setting the `LC_COLLATE` or `LC_ALL` environment variable to the value ‘`C`’, or enable the `globasciiranges` shell option.  

Within a bracket expression, character classes can be specified using the syntax `[:`class`:]`, where class is one of the following classes defined in the POSIX standard:  
```bash
alnum   alpha   ascii   blank   cntrl   digit   graph   lower
print   punct   space   upper   word    xdigit

```
 

A character class matches any character belonging to that class. The `word` character class matches letters, digits, and the character ‘`_`’.  

For instance, the following pattern will match any character belonging to the `space` character class in the current locale, then any upper case letter or ‘`!`’, a dot, and finally any lower case letter or a hyphen.   
```bash
[[:space:]][[:upper:]!].[-[:lower:]]

```
 

Within a bracket expression, an equivalence class can be specified using the syntax `[=`c`=]`, which matches all characters with the same collation weight (as defined by the current locale) as the character c.  

Within a bracket expression, the syntax `[.`symbol`.]` matches the collating symbol symbol.   

If the `extglob` shell option is enabled using the `shopt` builtin, the shell recognizes several extended pattern matching operators. In the following description, a pattern-list is a list of one or more patterns separated by a ‘`|`’. When matching filenames, the `dotglob` shell option determines the set of filenames that are tested, as described above. Composite patterns may be formed using one or more of the following sub-patterns:   `?(pattern-list)` 

Matches zero or one occurrence of the given patterns.   `*(pattern-list)` 

Matches zero or more occurrences of the given patterns.   `+(pattern-list)` 

Matches one or more occurrences of the given patterns.   `@(pattern-list)` 

Matches one of the given patterns.   `!(pattern-list)` 

Matches anything except one of the given patterns.   

The `extglob` option changes the behavior of the parser, since the parentheses are normally treated as operators with syntactic meaning. To ensure that extended matching patterns are parsed correctly, make sure that `extglob` is enabled before parsing constructs containing the patterns, including shell functions and command substitutions.  

When matching filenames, the `dotglob` shell option determines the set of filenames that are tested: when `dotglob` is enabled, the set of filenames includes all files beginning with ‘`.`’, but the filenames `.` and `..` must be matched by a pattern or sub-pattern that begins with a dot; when it is disabled, the set does not include any filenames beginning with ‘`.`’ unless the pattern or sub-pattern begins with a ‘`.`’. If the `globskipdots` shell option is enabled, the filenames `.` and `..` never appear in the set. As above, ‘`.`’ only has a special meaning when matching filenames.  

Complicated extended pattern matching against long strings is slow, especially when the patterns contain alternations and the strings contain multiple matches. Using separate matches against shorter strings, or using arrays of strings instead of a single long string, may be faster.       

### Quote Removal ¶

 

After the preceding expansions, all unquoted occurrences of the characters ‘`\`’, ‘`'`’, and ‘`"`’ that did not result from one of the above expansions are removed.       

## Redirections ¶

  

Before a command is executed, its input and output may be redirected using a special notation interpreted by the shell. Redirection allows commands’ file handles to be duplicated, opened, closed, made to refer to different files, and can change the files the command reads from and writes to. When used with the `exec` builtin, redirections modify file handles in the current shell execution environment. The following redirection operators may precede or appear anywhere within a simple command or may follow a command. Redirections are processed in the order they appear, from left to right.  

Each redirection that may be preceded by a file descriptor number may instead be preceded by a word of the form {varname}. In this case, for each redirection operator except `>&-` and `<&-`, the shell allocates a file descriptor greater than or equal to 10 and assigns it to {varname}. If {varname} precedes `>&-` or `<&-`, the value of varname defines the file descriptor to close. If {varname} is supplied, the redirection persists beyond the scope of the command, which allows the shell programmer to manage the file descriptor’s lifetime manually without using the `exec` builtin. The `varredir_close` shell option manages this behavior (see The Shopt Builtin).  

In the following descriptions, if the file descriptor number is omitted, and the first character of the redirection operator is ‘`<`’, the redirection refers to the standard input (file descriptor 0). If the first character of the redirection operator is ‘`>`’, the redirection refers to the standard output (file descriptor 1).  

The word following the redirection operator in the following descriptions, unless otherwise noted, is subjected to brace expansion, tilde expansion, parameter and variable expansion, command substitution, arithmetic expansion, quote removal, filename expansion, and word splitting. If it expands to more than one word, Bash reports an error.  

The order of redirections is significant. For example, the command  
```bash
ls > dirlist 2>&1

```
 

directs both standard output (file descriptor 1) and standard error (file descriptor 2) to the file dirlist, while the command  
```bash
ls 2>&1 > dirlist

```
 

directs only the standard output to file dirlist, because the standard error was made a copy of the standard output before the standard output was redirected to dirlist.  

Bash handles several filenames specially when they are used in redirections, as described in the following table. If the operating system on which Bash is running provides these special files, Bash uses them; otherwise it emulates them internally with the behavior described below.   `/dev/fd/fd` 

If fd is a valid integer, duplicate file descriptor fd.   `/dev/stdin` 

File descriptor 0 is duplicated.   `/dev/stdout` 

File descriptor 1 is duplicated.   `/dev/stderr` 

File descriptor 2 is duplicated.   `/dev/tcp/host/port` 

If host is a valid hostname or Internet address, and port is an integer port number or service name, Bash attempts to open the corresponding TCP socket.   `/dev/udp/host/port` 

If host is a valid hostname or Internet address, and port is an integer port number or service name, Bash attempts to open the corresponding UDP socket.   

A failure to open or create a file causes the redirection to fail.  

Redirections using file descriptors greater than 9 should be used with care, as they may conflict with file descriptors the shell uses internally.   
- Redirecting Input 
- Redirecting Output 
- Appending Redirected Output 
- Redirecting Standard Output and Standard Error 
- Appending Standard Output and Standard Error 
- Here Documents 
- Here Strings 
- Duplicating File Descriptors 
- Moving File Descriptors 
- Opening File Descriptors for Reading and Writing   

### Redirecting Input ¶

 

Redirecting input opens the file whose name results from the expansion of word for reading on file descriptor `n`, or the standard input (file descriptor 0) if `n` is not specified.  

The general format for redirecting input is:  
```bash
[n]<word

```
   

### Redirecting Output ¶

 

Redirecting output opens the file whose name results from the expansion of word for writing on file descriptor n, or the standard output (file descriptor 1) if n is not specified. If the file does not exist it is created; if it does exist it is truncated to zero size.  

The general format for redirecting output is:  
```bash
[n]>[|]word

```
 

If the redirection operator is ‘`>`’, and the `noclobber` option to the `set` builtin command has been enabled, the redirection fails if the file whose name results from the expansion of word exists and is a regular file. If the redirection operator is ‘`>|`’, or the redirection operator is ‘`>`’ and the `noclobber` option to the `set` builtin is not enabled, Bash attempts the redirection even if the file named by word exists.    

### Appending Redirected Output ¶

 

Redirecting output in this fashion opens the file whose name results from the expansion of word for appending on file descriptor n, or the standard output (file descriptor 1) if n is not specified. If the file does not exist it is created.  

The general format for appending output is:  
```bash
[n]>>word

```
   

### Redirecting Standard Output and Standard Error ¶

 

This construct redirects both the standard output (file descriptor 1) and the standard error output (file descriptor 2) to the file whose name is the expansion of word.  

There are two formats for redirecting standard output and standard error:  
```bash
&>word

```
 

and  
```bash
>&word

```
 

Of the two forms, the first is preferred. This is semantically equivalent to  
```bash
>word 2>&1

```
 

When using the second form, word may not expand to a number or ‘`-`’. If it does, other redirection operators apply (see Duplicating File Descriptors below) for compatibility reasons.    

### Appending Standard Output and Standard Error ¶

 

This construct appends both the standard output (file descriptor 1) and the standard error output (file descriptor 2) to the file whose name is the expansion of word.  

The format for appending standard output and standard error is:  
```bash
&>>word

```
 

This is semantically equivalent to  
```bash
>>word 2>&1

```
 

(see Duplicating File Descriptors below).    

### Here Documents ¶

 

This type of redirection instructs the shell to read input from the current source until it reads a line containing only delimiter (with no trailing blanks). All of the lines read up to that point then become the standard input (or file descriptor n if n is specified) for a command.  

The format of here-documents is:  
```bash
[n]<<[−]word
        here-document
delimiter

```
 

The shell does not perform parameter and variable expansion, command substitution, arithmetic expansion, or filename expansion on word.  

If any part of word is quoted, the delimiter is the result of quote removal on word, and the lines in the here-document are not expanded. If word is unquoted, delimiter is word itself, and the here-document text is treated similarly to a double-quoted string: all lines of the here-document are subjected to parameter expansion, command substitution, and arithmetic expansion, the character sequence `\newline` is treated literally, and ‘`\`’ must be used to quote the characters ‘`\`’, ‘`$`’, and ‘```’; however, double quote characters have no special meaning.  

If the redirection operator is ‘`<<-`’, the shell strips leading tab characters are stripped from input lines and the line containing delimiter. This allows here-documents within shell scripts to be indented in a natural fashion.  

If the delimiter is not quoted, the `\<newline>` sequence is treated as a line continuation: the two lines are joined and the backslash-newline is removed. This happens while reading the here-document, before the check for the ending delimiter, so joined lines can form the end delimiter.    

### Here Strings ¶

 

A variant of here documents, the format is:  
```bash
[n]<<< word

```
 

The word undergoes tilde expansion, parameter and variable expansion, command substitution, arithmetic expansion, and quote removal. Filename expansion and word splitting are not performed. The result is supplied as a single string, with a newline appended, to the command on its standard input (or file descriptor n if n is specified).    

### Duplicating File Descriptors ¶

 

The redirection operator  
```bash
[n]<&word

```
 

is used to duplicate input file descriptors. If word expands to one or more digits, file descriptor n is made to be a copy of that file descriptor. It is a redirection error if the digits in word do not specify a file descriptor open for input. If word evaluates to ‘`-`’, file descriptor n is closed. If n is not specified, this uses the standard input (file descriptor 0).  

The operator  
```bash
[n]>&word

```
 

is used similarly to duplicate output file descriptors. If n is not specified, this uses the standard output (file descriptor 1). It is a redirection error if the digits in word do not specify a file descriptor open for output. If word evaluates to ‘`-`’, file descriptor n is closed. As a special case, if n is omitted, and word does not expand to one or more digits or ‘`-`’, this redirects the standard output and standard error as described previously.    

### Moving File Descriptors ¶

 

The redirection operator  
```bash
[n]<&digit-

```
 

moves the file descriptor digit to file descriptor n, or the standard input (file descriptor 0) if n is not specified. digit is closed after being duplicated to n.  

Similarly, the redirection operator  
```bash
[n]>&digit-

```
 

moves the file descriptor digit to file descriptor n, or the standard output (file descriptor 1) if n is not specified.    

### Opening File Descriptors for Reading and Writing ¶

 

The redirection operator  
```bash
[n]<>word

```
 

opens the file whose name is the expansion of word for both reading and writing on file descriptor n, or on file descriptor 0 if n is not specified. If the file does not exist, it is created.       

## Executing Commands ¶

  
- Simple Command Expansion 
- Command Search and Execution 
- Command Execution Environment 
- Environment 
- Exit Status 
- Signals     

### Simple Command Expansion ¶

  

When the shell executes a simple command, it performs the following expansions, assignments, and redirections, from left to right, in the following order.   
-  The words that the parser has marked as variable assignments (those preceding the command name) and redirections are saved for later processing. 
-  The words that are not variable assignments or redirections are expanded (see Shell Expansions). If any words remain after expansion, the first word is taken to be the name of the command and the remaining words are the arguments. 
-  Redirections are performed as described above (see Redirections). 
-  The text after the ‘`=`’ in each variable assignment undergoes tilde expansion, parameter expansion, command substitution, arithmetic expansion, and quote removal before being assigned to the variable.  

If no command name results, the variable assignments affect the current shell environment. In the case of such a command (one that consists only of assignment statements and redirections), assignment statements are performed before redirections. Otherwise, the variables are added to the environment of the executed command and do not affect the current shell environment. If any of the assignments attempts to assign a value to a readonly variable, an error occurs, and the command exits with a non-zero status.  

If no command name results, redirections are performed, but do not affect the current shell environment. A redirection error causes the command to exit with a non-zero status.  

If there is a command name left after expansion, execution proceeds as described below. Otherwise, the command exits. If one of the expansions contained a command substitution, the exit status of the command is the exit status of the last command substitution performed. If there were no command substitutions, the command exits with a zero status.      

### Command Search and Execution ¶

   

After a command has been split into words, if it results in a simple command and an optional list of arguments, the shell performs the following actions.   
-  If the command name contains no slashes, the shell attempts to locate it. If there exists a shell function by that name, that function is invoked as described in Shell Functions. 
-  If the name does not match a function, the shell searches for it in the list of shell builtins. If a match is found, that builtin is invoked. 
-  If the name is neither a shell function nor a builtin, and contains no slashes, Bash searches each element of `$PATH` for a directory containing an executable file by that name. Bash uses a hash table to remember the full pathnames of executable files to avoid multiple `PATH` searches (see the description of `hash` in Bourne Shell Builtins). Bash performs a full search of the directories in `$PATH` only if the command is not found in the hash table. If the search is unsuccessful, the shell searches for a defined shell function named `command_not_found_handle`. If that function exists, it is invoked in a separate execution environment with the original command and the original command’s arguments as its arguments, and the function’s exit status becomes the exit status of that subshell. If that function is not defined, the shell prints an error message and returns an exit status of 127. 
-  If the search is successful, or if the command name contains one or more slashes, the shell executes the named program in a separate execution environment. Argument 0 is set to the name given, and the remaining arguments to the command are set to the arguments supplied, if any. 
-  If this execution fails because the file is not in executable format, and the file is not a directory, it is assumed to be a shell script, a file containing shell commands, and the shell executes it as described in Shell Scripts. 
-  If the command was not begun asynchronously, the shell waits for the command to complete and collects its exit status.      

### Command Execution Environment ¶

  

The shell has an execution environment, which consists of the following:   
- Open files inherited by the shell at invocation, as modified by redirections supplied to the `exec` builtin. 
- The current working directory as set by `cd`, `pushd`, or `popd`, or inherited by the shell at invocation. 
- The file creation mode mask as set by `umask` or inherited from the shell’s parent. 
- Current traps set by `trap`. 
- Shell parameters that are set by variable assignment or with `set` or inherited from the shell’s parent in the environment. 
- Shell functions defined during execution or inherited from the shell’s parent in the environment. 
- Options enabled at invocation (either by default or with command-line arguments) or by `set`. 
- Options enabled by `shopt` (see The Shopt Builtin). 
- Shell aliases defined with `alias` (see Aliases). 
- Various process IDs, including those of background jobs (see Lists of Commands), the value of `$$`, and the value of `$PPID`.  

When a simple command other than a builtin or shell function is to be executed, it is invoked in a separate execution environment that consists of the following. Unless otherwise noted, the values are inherited from the shell.   
- The shell’s open files, plus any modifications and additions specified by redirections to the command. 
- The current working directory. 
- The file creation mode mask. 
- Shell variables and functions marked for export, along with variables exported for the command, passed in the environment (see Environment). 
- Traps caught by the shell are reset to the values inherited from the shell’s parent, and traps ignored by the shell are ignored.  

A command invoked in this separate environment cannot affect the shell’s execution environment.  

A subshell is a copy of the shell process.  

Command substitution, commands grouped with parentheses, and asynchronous commands are invoked in a subshell environment that is a duplicate of the shell environment, except that traps caught by the shell are reset to the values that the shell inherited from its parent at invocation. Builtin commands that are invoked as part of a pipeline, except possibly in the last element depending on the value of the `lastpipe` shell option (see The Shopt Builtin), are also executed in a subshell environment. Changes made to the subshell environment cannot affect the shell’s execution environment.  

When the shell is in POSIX mode, subshells spawned to execute command substitutions inherit the value of the `-e` option from the parent shell. When not in POSIX mode, Bash clears the `-e` option in such subshells See the description of the `inherit_errexit` shell option (see Bash Builtin Commands) for how to control this behavior when not in POSIX mode.  

If a command is followed by a ‘`&`’ and job control is not active, the default standard input for the command is the empty file `/dev/null`. Otherwise, the invoked command inherits the file descriptors of the calling shell as modified by redirections.      

### Environment ¶

  

When a program is invoked it is given an array of strings called the environment. This is a list of name-value pairs, of the form `name=value`.  

Bash provides several ways to manipulate the environment. On invocation, the shell scans its own environment and creates a parameter for each name found, automatically marking it for `export` to child processes. Executed commands inherit the environment. The `export`, ‘`declare -x`’, and `unset` commands modify the environment by adding and deleting parameters and functions. If the value of a parameter in the environment is modified, the new value automatically becomes part of the environment, replacing the old. The environment inherited by any executed command consists of the shell’s initial environment, whose values may be modified in the shell, less any pairs removed by the `unset` and ‘`export -n`’ commands, plus any additions via the `export` and ‘`declare -x`’ commands.  

If any parameter assignment statements, as described in Shell Parameters, appear before a simple command, the variable assignments are part of that command’s environment for as long as it executes. These assignment statements affect only the environment seen by that command. If these assignments precede a call to a shell function, the variables are local to the function and exported to that function’s children.  

If the `-k` option is set (see The Set Builtin), then all parameter assignments are placed in the environment for a command, not just those that precede the command name.  

When Bash invokes an external command, the variable ‘`$_`’ is set to the full pathname of the command and passed to that command in its environment.      

### Exit Status ¶

  

The exit status of an executed command is the value returned by the `waitpid` system call or equivalent function. Exit statuses fall between 0 and 255, though, as explained below, the shell may use values above 125 specially. Exit statuses from shell builtins and compound commands are also limited to this range. Under certain circumstances, the shell will use special values to indicate specific failure modes.  

For the shell’s purposes, a command which exits with a zero exit status has succeeded. So while an exit status of zero indicates success, a non-zero exit status indicates failure. This seemingly counter-intuitive scheme is used so there is one well-defined way to indicate success and a variety of ways to indicate various failure modes.  

When a command terminates on a fatal signal whose number is N, Bash uses the value 128+N as the exit status.  

If a command is not found, the child process created to execute it returns a status of 127. If a command is found but is not executable, the return status is 126.  

If a command fails because of an error during expansion or redirection, the exit status is greater than zero.  

The exit status is used by the Bash conditional commands (see Conditional Constructs) and some of the list constructs (see Lists of Commands).  

All of the Bash builtins return an exit status of zero if they succeed and a non-zero status on failure, so they may be used by the conditional and list constructs. All builtins return an exit status of 2 to indicate incorrect usage, generally invalid options or missing arguments.  

The exit status of the last command is available in the special parameter $? (see Special Parameters).  

Bash itself returns the exit status of the last command executed, unless a syntax error occurs, in which case it exits with a non-zero value. See also the `exit` builtin command (see Bourne Shell Builtins.      

### Signals ¶

  

When Bash is interactive, in the absence of any traps, it ignores `SIGTERM` (so that ‘`kill 0`’ does not kill an interactive shell), and catches and handles `SIGINT` (so that the `wait` builtin is interruptible). When Bash receives a `SIGINT`, it breaks out of any executing loops. In all cases, Bash ignores `SIGQUIT`. If job control is in effect (see Job Control), Bash ignores `SIGTTIN`, `SIGTTOU`, and `SIGTSTP`.  

The `trap` builtin modifies the shell’s signal handling, as described below (see Bourne Shell Builtins.  

Non-builtin commands Bash executes have signal handlers set to the values inherited by the shell from its parent, unless `trap` sets them to be ignored, in which case the child process will ignore them as well. When job control is not in effect, asynchronous commands ignore `SIGINT` and `SIGQUIT` in addition to these inherited handlers. Commands run as a result of command substitution ignore the keyboard-generated job control signals `SIGTTIN`, `SIGTTOU`, and `SIGTSTP`.  

The shell exits by default upon receipt of a `SIGHUP`. Before exiting, an interactive shell resends the `SIGHUP` to all jobs, running or stopped. The shell sends `SIGCONT` to stopped jobs to ensure that they receive the `SIGHUP` (See Job Control, for more information about running and stopped jobs). To prevent the shell from sending the `SIGHUP` signal to a particular job, remove it from the jobs table with the `disown` builtin (see Job Control Builtins) or mark it not to receive `SIGHUP` using `disown -h`.  

If the `huponexit` shell option has been set using `shopt` (see The Shopt Builtin), Bash sends a `SIGHUP` to all jobs when an interactive login shell exits.  

If Bash is waiting for a command to complete and receives a signal for which a trap has been set, it will not execute the trap until the command completes. If Bash is waiting for an asynchronous command via the `wait` builtin, and it receives a signal for which a trap has been set, the `wait` builtin will return immediately with an exit status greater than 128, immediately after which the shell executes the trap.  

When job control is not enabled, and Bash is waiting for a foreground command to complete, the shell receives keyboard-generated signals such as `SIGINT` (usually generated by ‘`^C`’) that users commonly intend to send to that command. This happens because the shell and the command are in the same process group as the terminal, and ‘`^C`’ sends `SIGINT` to all processes in that process group. Since Bash does not enable job control by default when the shell is not interactive, this scenario is most common in non-interactive shells.  

When job control is enabled, and Bash is waiting for a foreground command to complete, the shell does not receive keyboard-generated signals, because it is not in the same process group as the terminal. This scenario is most common in interactive shells, where Bash attempts to enable job control by default. See Job Control, for a more in-depth discussion of process groups.  

When job control is not enabled, and Bash receives `SIGINT` while waiting for a foreground command, it waits until that foreground command terminates and then decides what to do about the `SIGINT`:   
-  If the command terminates due to the `SIGINT`, Bash concludes that the user meant to send the `SIGINT` to the shell as well, and acts on the `SIGINT` (e.g., by running a `SIGINT` trap, exiting a non-interactive shell, or returning to the top level to read a new command). 
-  If the command does not terminate due to `SIGINT`, the program handled the `SIGINT` itself and did not treat it as a fatal signal. In that case, Bash does not treat `SIGINT` as a fatal signal, either, instead assuming that the `SIGINT` was used as part of the program’s normal operation (e.g., `emacs` uses it to abort editing commands) or deliberately discarded. However, Bash will run any trap set on `SIGINT`, as it does with any other trapped signal it receives while it is waiting for the foreground command to complete, for compatibility.  

When job control is enabled, Bash does not receive keyboard-generated signals such as `SIGINT` while it is waiting for a foreground command. An interactive shell does not pay attention to the `SIGINT`, even if the foreground command terminates as a result, other than noting its exit status. If the shell is not interactive, and the foreground command terminates due to the `SIGINT`, Bash pretends it received the `SIGINT` itself (scenario 1 above), for compatibility.       

## Shell Scripts ¶

  

A shell script is a text file containing shell commands. When such a file is used as the first non-option argument when invoking Bash, and neither the `-c` nor `-s` option is supplied (see Invoking Bash), Bash reads and executes commands from the file, then exits. This mode of operation creates a non-interactive shell. If the filename does not contain any slashes, the shell first searches for the file in the current directory, and looks in the directories in `$PATH` if not found there.  

Bash tries to determine whether the file is a text file or a binary, and will not execute files it determines to be binaries.  

When Bash runs a shell script, it sets the special parameter `0` to the name of the file, rather than the name of the shell, and the positional parameters are set to the remaining arguments, if any are given. If no additional arguments are supplied, the positional parameters are unset.  

A shell script may be made executable by using the `chmod` command to turn on the execute bit. When Bash finds such a file while searching the `$PATH` for a command, it creates a new instance of itself to execute it. In other words, executing  
```bash
filename arguments

```
 

is equivalent to executing  
```bash
bash filename arguments

```
 

if `filename` is an executable shell script. This subshell reinitializes itself, so that the effect is as if a new shell had been invoked to interpret the script, with the exception that the locations of commands remembered by the parent (see the description of `hash` in Bourne Shell Builtins) are retained by the child.  

The GNU operating system, and most versions of Unix, make this a part of the operating system’s command execution mechanism. If the first line of a script begins with the two characters ‘`#!`’, the remainder of the line specifies an interpreter for the program and, depending on the operating system, one or more optional arguments for that interpreter. Thus, you can specify Bash, `awk`, Perl, or some other interpreter and write the rest of the script file in that language.  

The arguments to the interpreter consist of one or more optional arguments following the interpreter name on the first line of the script file, followed by the name of the script file, followed by the rest of the arguments supplied to the script. The details of how the interpreter line is split into an interpreter name and a set of arguments vary across systems. Bash will perform this action on operating systems that do not handle it themselves. Note that some older versions of Unix limit the interpreter name and a single argument to a maximum of 32 characters, so it’s not portable to assume that using more than one argument will work.  

Bash scripts often begin with `#! /bin/bash` (assuming that Bash has been installed in `/bin`), since this ensures that Bash will be used to interpret the script, even if it is executed under another shell. It’s a common idiom to use `env` to find `bash` even if it’s been installed in another directory: `#!/usr/bin/env bash` will find the first occurrence of `bash` in `$PATH`.
