using {
    vector_sample.db.idea as idea
} from '../../db/model';
service ideaservice @(requires:'authenticated-user') { 
    entity Idea as projection on  idea.Idea;
}

