## SplFileInfo::__construct

Construct a new SplFileInfo object

Creates a new SplFileInfo object for the file_name specified. The file does not need to exist, or be readable.

filename Path to the file.

SplFileInfo::__construct example <?php $info = new SplFileInfo('example.php'); if ($info->isFile()) { echo $info->getRealPath(); } ?>
