# Merge Support Functions
  

 PostgreSQL includes one merge support function that may be used in the `RETURNING` list of a  command to identify the action taken for each row; see .   

# Merge Support Functions
    

 Function  

 Description      

  `merge_action` ( ) text  

 Returns the merge action command executed for the current row. This will be `'INSERT'`, `'UPDATE'`, or `'DELETE'`.      

 Example: 

```sql

```

  

 Note that this function can only be used in the `RETURNING` list of a `MERGE` command. It is an error to use it in any other part of a query.
