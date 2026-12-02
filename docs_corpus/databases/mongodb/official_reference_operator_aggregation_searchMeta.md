===============================

# $searchMeta (aggregation stage)

``searchMeta`` returns different :ref:`types of metadata result 
<fts-metadata-results>` documents for {+fts+} queries on the field 
or fields in an Atlas collection. The fields must be covered by a 
:atlas:`{+fts+} </reference/atlas-search/index-definitions/>` 
index. See:

- :atlas:`Index Definitions
  </reference/atlas-search/index-definitions/>` to learn more about 
  creating and managing {+fts+} indexes.
- :atlas:`{+fts+} Aggregation Pipeline Stages
  </reference/atlas-search/query-syntax/>` to learn more about the 
  ``$searchMeta`` pipeline stage syntax, usage, and results.

> **Note:** 

   The ``$searchMeta`` aggregation pipeline stage is available for 
   collections hosted on: 
   
   - :atlas:`MongoDB Atlas </>`.
   - `MongoDB Enterprise` deployments running 
     version 8.2 or later with the `{+k8s-op-short+}`.
   - `MongoDB Community` deployments 
     running version 8.2 or later.
    
   To learn more, see :atlas:`{+fts+} </atlas-search/>`.
