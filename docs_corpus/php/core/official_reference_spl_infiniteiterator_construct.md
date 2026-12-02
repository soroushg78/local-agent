## InfiniteIterator::__construct

Constructs an InfiniteIterator

Constructs an InfiniteIterator from an Iterator.

iterator The iterator to infinitely iterate over.

InfiniteIterator::__construct example <?php $arrayit = new ArrayIterator(array('cat','dog')); $infinite = new InfiniteIterator($arrayit); $limit = new LimitIterator($infinite, 0, 7); foreach($limit as $value) { echo "$value\n"; } ?> cat dog cat dog cat dog cat

InfiniteIterator::next
