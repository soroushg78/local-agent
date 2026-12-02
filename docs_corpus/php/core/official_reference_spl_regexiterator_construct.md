## RegexIterator::__construct

Create a new RegexIterator

Create a new RegexIterator which filters an Iterator using a regular expression.

iterator The iterator to apply this regex filter to. pattern The regular expression to match. mode Operation mode, see RegexIterator::setMode for a list of modes. flags Special flags, see RegexIterator::setFlags for a list of available flags. pregFlags The regular expression flags. These flags depend on the operation mode parameter: RegexIterator preg_flags operation mode available flags RegexIterator::ALL_MATCHES See preg_match_all. RegexIterator::GET_MATCH See preg_match. RegexIterator::MATCH See preg_match. RegexIterator::REPLACE none. RegexIterator::SPLIT See preg_split.

Throws an InvalidArgumentException if the pattern argument is invalid.

RegexIterator::__construct example Creates a new RegexIterator that filters all strings that start with 'test'. <?php $arrayIterator = new ArrayIterator(array('test 1', 'another test', 'test 123')); $regexIterator = new RegexIterator($arrayIterator, '/^test/'); foreach ($regexIterator as $value) { echo $value . "\n"; } ?> test 1 test 123

preg_match preg_match_all preg_replace preg_split
