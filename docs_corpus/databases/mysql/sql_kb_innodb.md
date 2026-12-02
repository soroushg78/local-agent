#  InnoDB 
 

 

 

InnoDB is a general-purpose storage engine, and the default in MariaDB.   
-  

  

     

####  InnoDB Architecture for MariaDB Enterprise Server
  Overview ComponentDescription Background Thread PoolAn in    
-  

  

     

####  InnoDB Versions
  From MariaDB 10.2, InnoDB is the default storage engine.    
-  

  

 

1     

####  InnoDB Limitations
  The InnoDB storage engine has the following limitations.    
-  

  

     

####  InnoDB Troubleshooting
  Guidelines when troubleshooting problems with InnoDB .    
-  

  

 

3     

####  InnoDB System Variables
  List and description of InnoDB-related server system variables.    
-  

  

 

2     

####  InnoDB Server Status Variables
 

 under: » MariaDB Server Documentation » High Availability & Performance Tuning » Optimization and Tuning » System Variables   List and description of InnoDB status variables.    
-  

  

 

3     

####  AUTO_INCREMENT Handling in InnoDB
  AUTO_INCREMENT handling in InnoDB and the lock modes.    
-  

  

 

2     

####  InnoDB Buffer Pool
  The most important memory buffer used by InnoDB.    
-  

  

     

####  InnoDB Change Buffering
  Buffering INSERT, UPDATE and DELETE statements for greater efficiency.    
-  

  

     

####  InnoDB Doublewrite Buffer
  Buffer used for recovering from half-written pages.    
-  

  

     

####  InnoDB Tablespaces
  Information on tablespaces in InnoDB, including an overview, system tablesp...    
-  

  

     

####  InnoDB File Format
  Description of the file formats supported by InnoDB.    
-  

  

     

####  InnoDB Row Formats
  InnoDB's row formats are REDUNDANT, COMPACT, DYNAMIC, and COMPRESSED.    
-  

  

     

####  InnoDB Strict Mode
  InnoD strict mode makes InnoDB more reliable.    
-  

  

 

2     

####  InnoDB Redo Log
  The redo log is used by InnoDB during crash recovery.    
-  

  

 

2     

####  InnoDB Undo Log
  InnoDB Undo log.    
-  

  

     

####  InnoDB Page Flushing
  Configuring when and how InnoDB flushes dirty pages to disk.    
-  

  

     

####  InnoDB Purge
  Purge process to remove old versions of a row from the undo log.    
-  

  

     

####  InnoDB Asynchronous I/O
  InnoDB uses asynchronous I/O to read from and write to disk asynchronously.    
-  

  

     

####  Information Schema InnoDB Tables
 

 under: » MariaDB Server Documentation » Using MariaDB Server » SQL Statements & Structure » SQL Statements » Administrative SQL Statements » System Tables » Information Schema » Information Schema Tables   All InnoDB-specific Information Schema tables.    
-  

  

     

####  InnoDB Online DDL
  InnoDB tables support online DDL in certain circumstances.    
-  

  

     

####  Binary Log Group Commit and InnoDB Flushing Performance
  Improvement for group commit for InnoDB transactions with the binary log enabled.    
-  

  

 

24     

####  InnoDB Page Compression
  InnoDB page compression, which is more sophisticated than the COMPRESSED row format.    
-  

  

     

####  InnoDB Data Scrubbing
  Ensuring data is completely removed when deleted.    
-  

  

     

####  InnoDB Lock Modes
  InnoDB supports a number of lock modes to ensure that concurrent write operations never collide.    
-  

  

     

####  InnoDB Monitors
  Standard Monitor, Lock Monitor, Tablespace Monitor and the Table Monitor.    
-  

  

     

####  InnoDB Encryption Overview
 

 under: » MariaDB Server Documentation » MariaDB Administration » User & Server Security » Securing MariaDB » Encryption » Data-at-Rest Encryption » InnoDB Encryption   Data-at-rest encryption for tables that use the InnoDB storage engine.    
-  

  

     

####  InnoDB - Unmaintained
  Articles that apply only to old, unmaintained versions of MariaDB.    
-  

  

     

####  MariaDB Enterprise Server InnoDB Operations
  Overview OperationDescription Configure the Buffer PoolAn in-memory cache that i    
-  

  

     

####  InnoDB Storage Engine Introduction
  Overview MariaDB Enterprise Server uses the InnoDB storage engine by defau...     

 There are 11 related questions.  

  
-  ← Choosing the Right Storage Engine   
-  ↑ Storage Engines ↑   
-  MariaDB ColumnStore →     

 Content reproduced on this site is the property of its respective owners, and this content is not reviewed in advance by MariaDB. The views, information and opinions expressed by this content do not necessarily represent those of MariaDB or any other party.
