# Linux CLI Reference: Text Streams Json


## grep

> Find patterns in files using `regex`es.
> See also: `rg`, `regex`.
> More information: <https://www.gnu.org/software/grep/manual/grep.html>.

- Search for a pattern within files:

`grep "{{search_pattern}}" {{path/to/file1 path/to/file2 ...}}`

- Search for an exact string (disables `regex`es):

`grep {{[-F|--fixed-strings]}} "{{exact_string}}" {{path/to/file}}`

- Search for a pattern in all files recursively in a directory, ignoring binary files:

`grep {{[-rI|--recursive --binary-files=without-match]}} "{{search_pattern}}" {{path/to/directory}}`

- Print 3 lines of [C]ontext around, [B]efore, or [A]fter each match:

`grep {{--context|--before-context|--after-context}} 3 "{{search_pattern}}" {{path/to/file}}`

- Print file name and line number for each match with color output:

`grep {{[-Hn|--with-filename --line-number]}} --color=always "{{search_pattern}}" {{path/to/file}}`

- Print only the matched text:

`grep {{[-o|--only-matching]}} "{{search_pattern}}" {{path/to/file}}`

- Read data from `stdin` and do not print lines that match a pattern:

`cat {{path/to/file}} | grep {{[-v|--invert-match]}} "{{search_pattern}}"`

- Use extended `regex`es (supports `?`, `+`, `{}`, `()`, and `|`), in case-insensitive mode:

`grep {{[-Ei|--extended-regexp --ignore-case]}} "{{search_pattern}}" {{path/to/file}}`

## rg

> Ripgrep, a recursive line-oriented search tool.
> Aims to be a faster alternative to `grep`.
> More information: <https://github.com/BurntSushi/ripgrep/blob/master/GUIDE.md>.

- Recursively search current directory for a pattern (`regex`):

`rg {{pattern}}`

- Recursively search for a pattern in a file or directory:

`rg {{pattern}} {{path/to/file_or_directory}}`

- Search for a literal string pattern:

`rg {{[-F|--fixed-strings]}} -- {{string}}`

- Include hidden files and entries listed in `.gitignore`:

`rg {{[-.|--hidden]}} --no-ignore {{pattern}}`

- Only search the files matching the `glob` pattern(s) (e.g. `README.*`, use `!filename_pattern` to exclude instead):

`rg {{pattern}} {{[-g|--glob]}} '{{filename_glob_pattern}}'`

- Recursively list filenames in the current directory and highlight ones that match a pattern:

`rg --files | rg {{[--passthru|--passthrough]}} {{pattern}}`

- Only list matched files (useful when piping to other commands):

`rg {{[-l|--files-with-matches]}} {{pattern}}`

- Show lines that do not match the pattern:

`rg {{[-v|--invert-match]}} {{pattern}}`

## sed

> GNU stream editor for filtering and transforming text.
> See also: `awk`, `ed`.
> More information: <https://www.gnu.org/software/sed/manual/sed.html>.

- [s]ubstitute all occurrences of "apple" with "mango" on all lines, print to `stdout`:

`{{command}} | sed 's/apple/mango/g'`

- Replace "apple" with "mango" in-place in a file (overwriting original file):

`sed {{[-i|--in-place]}} 's/apple/mango/g' {{path/to/file}}`

- Run multiple substitutions in one command:

`{{command}} | sed -e '{{s/apple/mango/g}}' -e '{{s/orange/lime/g}}'`

- Use a custom delimiter (useful when the pattern contains slashes):

`{{command}} | sed '{{s#////#____#g}}'`

- [d]elete lines 1 to 5 of a file and back up the original file with a `.orig` extension:

`sed {{[-i|--in-place=]}}.orig '1,5d' {{path/to/file}}`

- [p]rint only the first line to `stdout`:

`{{command}} | sed {{[-n|--quiet]}} '1p'`

- [i]nsert a new line at the beginning of a file, overwriting the original file:

`sed {{[-i|--in-place]}} '1i\your new line text\' {{path/to/file}}`

- Delete blank lines (with or without spaces/tabs) from a file, overwriting the original file:

`sed {{[-i|--in-place]}} '/^[[:space:]]*$/d' {{path/to/file}}`

## awk

> A versatile programming language for working on files.
> Note: Different implementations of AWK often make this a symlink of their binary.
> See also: `gawk`.
> More information: <https://github.com/onetrueawk/awk>.

- Print the fifth column (a.k.a. field) in a space-separated file:

`awk '{print $5}' {{path/to/file}}`

- Print the second column of the lines containing "string1" in a space-separated file:

`awk '/{{string1}}/ {print $2}' {{path/to/file}}`

- Print the last column of each line in a file, using a comma (instead of space) as a field separator:

`awk -F ',' '{print $NF}' {{path/to/file}}`

- Sum the values in the first column of a file and print the total:

`awk '{s+=$1} END {print s}' {{path/to/file}}`

- Print every third line starting from the first line:

`awk 'NR%3==1' {{path/to/file}}`

- Print different values based on conditions:

`awk '{if ($1 == "string1") print "Exact match string1"; else if ($1 ~ "string2") print "Partial match string2"; else print "string3"}' {{path/to/file}}`

- Print all the lines which the 10th column value is between a min and a max:

`awk '($10 >= {{min_value}} && $10 <= {{max_value}})' {{path/to/file}}`

- Print table of users with UID >=1000 with header and formatted output, using colon as separator (`%-20s` mean: 20 left-align string characters, `%6s` means: 6 right-align string characters):

`awk 'BEGIN {FS=":";printf "%-20s %6s %25s\n", "Name", "UID", "Shell"} $3 >= 1000 {printf "%-20s %6d %25s\n", $1, $3, $7}' /etc/passwd`

## find

> Find files or directories under a directory tree, recursively.
> See also: `fd`.
> More information: <https://manned.org/find>.

- Find files by extension:

`find {{path/to/directory}} -name '{{*.ext}}'`

- Find files matching multiple path/name patterns:

`find {{path/to/directory}} -path '{{*/path/*/*.ext}}' -or -name '{{*pattern*}}'`

- Find directories matching a given name, in case-insensitive mode:

`find {{path/to/directory}} -type d -iname '{{*lib*}}'`

- Find files matching a given pattern, excluding specific paths:

`find {{path/to/directory}} -name '{{*.py}}' -not -path '{{*/site-packages/*}}'`

- Find files matching a given size range, limiting the recursive depth to "1":

`find {{path/to/directory}} -maxdepth 1 -size {{+500k}} -size {{-10M}}`

- Run a command for each file (use `{}` within the command to access the filename):

`find {{path/to/directory}} -name '{{*.ext}}' -exec {{wc -l}} {} \;`

- Find all files modified today and pass the results to a single command as arguments:

`find {{path/to/directory}} -daystart -mtime {{-1}} -exec {{tar -cvf archive.tar}} {} \+`

- Search for either empty files or directories and delete them verbosely:

`find {{path/to/directory}} -type {{f|d}} -empty -delete -print`

## xargs

> Execute a command with piped arguments coming from another command, a file, etc.
> The input is treated as a single block of text and split into separate pieces on spaces, tabs, newlines, and end-of-file.
> See also: `parallel`.
> More information: <https://www.gnu.org/software/findutils/manual/find.html#xargs-options>.

- Run a command using the input data as arguments:

`{{arguments_source}} | xargs {{command}}`

- Run multiple chained commands on the input data:

`{{arguments_source}} | xargs sh -c "{{command1}} && {{command2}} | {{command3}}"`

- Execute a new command with each argument:

`{{arguments_source}} | xargs {{[-n|--max-args]}} 1 {{command}}`

- Raise the parallel process limit to 10 (default is 1; 0 means as many processes as possible):

`{{arguments_source}} | xargs {{[-P|--max-procs]}} 10 {{[-n|--max-args]}} {{1}} {{command}}`

- Execute the command once for each input line, replacing any occurrences of the placeholder (here marked as `_`) with the input line:

`{{arguments_source}} | xargs -I _ {{command}} _ {{optional_extra_arguments}}`

- Prompt user for confirmation before executing command (confirm with `y` or `Y`):

`{{arguments_source}} | xargs {{[-p|--interactive]}} {{command}}`

- Read a file for arguments to be given to a command:

`xargs {{[-a|--arg-file]}} {{path/to/file}} {{command}}`

- Allow the command to access the terminal for interactive input:

`{{arguments_source}} | xargs {{[-o|--open-tty]}} {{command}}`

## cat

> Print and concatenate files.
> See also: `bat`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/cat-invocation.html>.

- Print the contents of a file to `stdout`:

`cat {{path/to/file}}`

- Concatenate several files into an output file:

`cat {{path/to/file1 path/to/file2 ...}} >{{path/to/output_file}}`

- Append several files to an output file:

`cat {{path/to/file1 path/to/file2 ...}} >>{{path/to/output_file}}`

- Write to a file interactively:

`cat >{{path/to/file}}`

- Number all output lines:

`cat {{[-n|--number]}} {{path/to/file}}`

- Display all characters, including tabs, line endings, and non-printing characters:

`cat {{[-A|--show-all]}} {{path/to/file}}`

- Omit repeating empty lines:

`cat {{[-s|--squeeze-blank]}} {{path/to/file}}`

- Pass file contents to another program through `stdin`:

`cat {{path/to/file}} | {{program}}`

## head

> Output the first part of files.
> See also: `tail`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/head-invocation.html>.

- Show first 10 lines in a file:

`head {{path/to/file}}`

- Show first 10 lines of multiple files:

`head {{path/to/file1 path/to/file2 ...}}`

- Output the first 5 lines of a file:

`head {{[-5|--lines 5]}} {{path/to/file}}`

- Output the first few lines of a file:

`head {{[-n|--lines]}} {{count}} {{path/to/file}}`

- Output the first few bytes of a file:

`head {{[-c|--bytes]}} {{count}} {{path/to/file}}`

- Output everything but the last few lines of a file:

`head {{[-n|--lines]}} -{{count}} {{path/to/file}}`

- Output everything but the last few bytes of a file:

`head {{[-c|--bytes]}} -{{count}} {{path/to/file}}`

## tail

> Display the last part of a file.
> See also: `head`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/tail-invocation.html>.

- Show last 10 lines in a file:

`tail {{path/to/file}}`

- Show last 10 lines of multiple files:

`tail {{path/to/file1 path/to/file2 ...}}`

- Show last 5 lines in file:

`tail {{[-5|--lines 5]}} {{path/to/file}}`

- Print a file from a specific line number:

`tail {{[-n|--lines]}} +{{count}} {{path/to/file}}`

- Print a specific count of bytes from the end of a given file:

`tail {{[-c|--bytes]}} {{count}} {{path/to/file}}`

- Print the last lines of a given file and keep reading it until `<Ctrl c>`:

`tail {{[-f|--follow]}} {{path/to/file}}`

- Keep reading file until `<Ctrl c>`, even if the file is inaccessible:

`tail {{[-F|--retry --follow]}} {{path/to/file}}`

- Show last `count` lines in a file and refresh every `seconds` seconds:

`tail {{[-n|--lines]}} {{count}} {{[-s|--sleep-interval]}} {{seconds}} {{[-f|--follow]}} {{path/to/file}}`

## less

> Open a file for interactive reading, allowing scrolling and search.
> More information: <https://manned.org/less>.

- Open a file for interactive reading:

`less {{path/to/source_file}}`

- Page down/up:

`{{<Space>|<b>}}`

- Go to end/start of file:

`{{<G>|<g>}}`

- Forward search for a string (press `<n>`/`<N>` to go to next/previous match):

`</>{{pattern}}`

- Backward search for a string (press `<n>`/`<N>` to go to next/previous match):

`<?>{{pattern}}`

- Follow the output of the currently opened file:

`<F>`

- Open the current file in an editor:

`<v>`

- Exit:

`<q>`

## tee

> Read from `stdin` and write to `stdout` and files (or commands).
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/tee-invocation.html>.

- Copy `stdin` to each file, and also to `stdout`:

`echo "example" | tee {{path/to/file}}`

- Append to the given files, do not overwrite:

`echo "example" | tee {{[-a|--append]}} {{path/to/file}}`

- Print `stdin` to the terminal, and also pipe it into another program for further processing:

`echo "example" | tee {{/dev/tty}} | {{xargs printf "[%s]"}}`

- Create a directory called "example", count the number of characters in "example", and write "example" to the terminal:

`echo "example" | tee >(xargs mkdir) >(wc {{[-c|--bytes]}})`

## sort

> Sort lines of text files.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/sort-invocation.html>.

- Sort a file in ascending order:

`sort {{path/to/file}}`

- Sort a file in descending order:

`sort {{[-r|--reverse]}} {{path/to/file}}`

- Sort a file in case-insensitive way:

`sort {{[-f|--ignore-case]}} {{path/to/file}}`

- Sort a file using numeric rather than alphabetic order:

`sort {{[-n|--numeric-sort]}} {{path/to/file}}`

- Sort `/etc/passwd` by the 3rd field onward of each line numerically, using `:` as a field separator:

`sort {{[-t|--field-separator]}} : {{[-k|--key]}} 3n /etc/passwd`

- Sort `/etc/passwd` numerically by the 3rd field, and when items in the 3rd field are equal, sort by the 4th field by numbers with exponents:

`sort {{[-t|--field-separator]}} : {{[-k|--key]}} 3,3n {{[-k|--key]}} 4,4g /etc/passwd`

- Sort a file preserving only unique lines:

`sort {{[-u|--unique]}} {{path/to/file}}`

- Sort a file, printing the output to the specified output file (can be used to sort a file in-place):

`sort {{[-o|--output]}} {{path/to/output_file}} {{path/to/input_file}}`

## uniq

> Output the unique lines from an input or file.
> Since it does not detect repeated lines unless they are adjacent, we need to sort them first.
> See also: `sort`.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/uniq-invocation.html>.

- Display each line once:

`sort {{path/to/file}} | uniq`

- Display only unique lines:

`sort {{path/to/file}} | uniq {{[-u|--unique]}}`

- Display only duplicate lines:

`sort {{path/to/file}} | uniq {{[-d|--repeated]}}`

- Display each line once without case sensitivity:

`sort {{path/to/file}} | uniq {{[-i|--ignore-case]}}`

- Display number of occurrences of each line along with that line:

`sort {{path/to/file}} | uniq {{[-c|--count]}}`

- Display number of occurrences of each line, sorted by the most frequent:

`sort {{path/to/file}} | uniq {{[-c|--count]}} | sort {{[-nr|--numeric-sort --reverse]}}`

- Compare only the first 10 characters on each line for uniqueness:

`sort {{path/to/file}} | uniq {{[-w|--check-chars]}} 10`

- Compare text after the first 5 characters on each line for uniqueness:

`sort {{path/to/file}} | uniq {{[-s|--skip-chars]}} 5`

## wc

> Count lines, words, and bytes.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/wc-invocation.html>.

- Count all lines in a file:

`wc {{[-l|--lines]}} {{path/to/file}}`

- Count all words in a file:

`wc {{[-w|--words]}} {{path/to/file}}`

- Count all bytes in a file:

`wc {{[-c|--bytes]}} {{path/to/file}}`

- Count all characters in a file (taking multi-byte characters into account):

`wc {{[-m|--chars]}} {{path/to/file}}`

- Count all lines, words, and bytes from `stdin`:

`{{find .}} | wc`

- Count the length of the longest line in number of characters:

`wc {{[-L|--max-line-length]}} {{path/to/file}}`

## cut

> Cut out fields from `stdin` or files.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/cut-invocation.html>.

- Print the fifth character on each line:

`{{command}} | cut {{[-c|--characters]}} 5`

- Print the fifth to tenth character of each line of the specified file:

`cut {{[-c|--characters]}} 5-10 {{path/to/file}}`

- Split each line in a file by a delimiter into fields and print fields two and six (default delimiter is `TAB`):

`cut {{[-f|--fields]}} 2,6 {{path/to/file}}`

- Split each line by the specified delimiter and print all from the second field onward:

`{{command}} | cut {{[-d|--delimiter]}} "{{delimiter}}" {{[-f|--fields]}} 2-`

- Use space as a delimiter and print only the first 3 fields:

`{{command}} | cut {{[-d|--delimiter]}} " " {{[-f|--fields]}} -3`

- Only print lines that contain the delimiter:

`{{command}} | cut {{[-d|--delimiter]}} "{{:}}" {{[-f|--fields]}} {{1}} {{[-s|--only-delimited]}}`

- Print specific fields of lines that use `NUL` to terminate lines instead of newlines:

`{{find . -print0}} | cut {{[-z|--zero-terminated]}} {{[-d|--delimiter]}} "{{/}}" {{[-f|--fields]}} {{2}}`

## tr

> Translate characters: run replacements based on single characters and character sets.
> More information: <https://www.gnu.org/software/coreutils/manual/html_node/tr-invocation.html>.

- Replace all occurrences of a character in a file, and print the result:

`tr <{{path/to/file}} {{find_character}} {{replace_character}}`

- Replace all occurrences of a character from another command's output:

`echo {{text}} | tr {{find_character}} {{replace_character}}`

- Map each character of the first set to the corresponding character of the second set:

`tr <{{path/to/file}} '{{abcd}}' '{{jkmn}}'`

- Delete all occurrences of the specified set of characters from the input:

`tr <{{path/to/file}} {{[-d|--delete]}} '{{input_characters}}'`

- Compress a series of identical characters to a single character:

`tr <{{path/to/file}} {{[-s|--squeeze-repeats]}} '{{input_characters}}'`

- Translate the contents of a file to upper-case:

`tr <{{path/to/file}} "[:lower:]" "[:upper:]"`

- Strip out non-printable characters from a file:

`tr <{{path/to/file}} {{[-cd|--complement --delete]}} "[:print:]"`

## diff

> Compare files and directories.
> See also: `delta`, `difft`.
> More information: <https://manned.org/diff>.

- Compare files (lists changes to turn `old_file` into `new_file`):

`diff {{path/to/old_file}} {{path/to/new_file}}`

- Compare files, ignoring white spaces:

`diff {{[-w|--ignore-all-space]}} {{path/to/old_file}} {{path/to/new_file}}`

- Compare files, showing the differences side by side:

`diff {{[-y|--side-by-side]}} {{path/to/old_file}} {{path/to/new_file}}`

- Compare files, showing the differences in unified format (as used by `git diff`):

`diff {{[-u|--unified]}} {{path/to/old_file}} {{path/to/new_file}}`

- Compare directories recursively (shows names for differing files/directories as well as changes made to files):

`diff {{[-r|--recursive]}} {{path/to/old_directory}} {{path/to/new_directory}}`

- Compare directories, only showing the names of files that differ:

`diff {{[-r|--recursive]}} {{[-q|--brief]}} {{path/to/old_directory}} {{path/to/new_directory}}`

- Create a patch file for Git from the differences of two text files, treating nonexistent files as empty:

`diff {{[-a|--text]}} {{[-u|--unified]}} {{[-N|--new-file]}} {{path/to/old_file}} {{path/to/new_file}} >{{path/to/diff.patch}}`

- Compare files, showing output in color, trying hard to find the smallest set of changes:

`diff {{[-d|--minimal]}} --color=always {{path/to/old_file}} {{path/to/new_file}}`

## jq

> A JSON processor that uses a domain-specific language (DSL).
> More information: <https://jqlang.org/manual/>.

- Execute a specific expression only using the `jq` binary (print a colored and formatted JSON output):

`jq '.' {{path/to/file.json}}`

- Execute a specific script:

`{{cat path/to/file.json}} | jq {{[-f|--from-file]}} {{path/to/script.jq}}`

- Pass specific arguments:

`{{cat path/to/file.json}} | jq {{--arg "name1" "value1" --arg "name2" "value2" ...}} '{{. + $ARGS.named}}'`

- Create new JSON object via old JSON objects from multiple files:

`{{cat path/to/multiple_json_file_*.json}} | jq '{{{newKey1: .key1, newKey2: .key2.nestedKey, ...}}}'`

- Print specific array items:

`{{cat path/to/file.json}} | jq '{{.[index1], .[index2], ...}}'`

- Print all array/object values:

`{{cat path/to/file.json}} | jq '.[]'`

- Print objects with 2-condition filter in array:

`{{cat path/to/file.json}} | jq '.[] | select((.key1=="value1") and .key2=="value2")'`

- Add/remove specific keys:

`{{cat path/to/file.json}} | jq '. {{+|-}} {{{"key1": "value1", "key2": "value2", ...}}}'`

## yq

> A lightweight and portable YAML processor.
> More information: <https://mikefarah.gitbook.io/yq/>.

- Output a YAML file, in pretty-print format (v4+):

`yq eval {{path/to/file.yaml}}`

- Output a YAML file, in pretty-print format (v3):

`yq read {{path/to/file.yaml}} {{[-C|--colors]}}`

- Output the first element in a YAML file that contains only an array (v4+):

`yq eval '.[0]' {{path/to/file.yaml}}`

- Output the first element in a YAML file that contains only an array (v3):

`yq read {{path/to/file.yaml}} '[0]'`

- Set (or overwrite) a key to a value in a file (v4+):

`yq eval '.{{key}} = "{{value}}"' {{[-i|--inplace]}} {{path/to/file.yaml}}`

- Set (or overwrite) a key to a value in a file (v3):

`yq write {{[-i|--inplace]}} {{path/to/file.yaml}} '{{key}}' '{{value}}'`

- Merge two files and print to `stdout` (v4+):

`yq eval-all 'select(filename == "{{path/to/file1.yaml}}") * select(filename == "{{path/to/file2.yaml}}")' {{path/to/file1.yaml}} {{path/to/file2.yaml}}`

- Merge two files and print to `stdout` (v3):

`yq merge {{path/to/file1.yaml}} {{path/to/file2.yaml}} {{[-C|--colors]}}`

## base64

> Encode or decode file or `stdin` to/from Base64, to `stdout`.
> More information: <https://manned.org/base64>.

- Encode a file:

`base64 {{path/to/file}}`

- Wrap encoded output at a specific width (`0` disables wrapping):

`base64 {{[-w|--wrap]}} {{0|76|...}} {{path/to/file}}`

- Decode a file:

`base64 {{[-d|--decode]}} {{path/to/file}}`

- Encode from `stdin`:

`{{command}} | base64`

- Decode from `stdin`:

`{{command}} | base64 {{[-d|--decode]}}`
