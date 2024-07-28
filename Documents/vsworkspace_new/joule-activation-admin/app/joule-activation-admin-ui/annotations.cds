using RequestService as service from '../../srv/requests/RequestService';
using from '../../srv/requests/RequestServiceView';



annotate service.Requests with @(
    UI.Facets : [
        {
            $Type : 'UI.ReferenceFacet',
            Label : 'Customer Information',
            ID : 'GeneralInformation',
            Target : '@UI.FieldGroup#generalInformation',
        },
        {
            $Type : 'UI.ReferenceFacet',
            Label : 'contact',
            ID : 'Contact',
            Target : 'contact/@UI.LineItem#Contact',
        },
    ]
);
