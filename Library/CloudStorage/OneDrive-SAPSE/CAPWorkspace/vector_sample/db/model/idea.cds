namespace vector_sample.db.idea;

using {
     
     cuid,
     managed,

} from '@sap/cds/common';

entity Idea: cuid,managed{

    description : String(100);
    businessValue : String(200);
    
}


