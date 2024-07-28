using { RequestService } from './RequestService';
annotate RequestService.Requests with @(

 UI.Facets : [
        {
            Label : 'Customer Information',
            ID    : 'GeneralInformation',
            $Type : 'UI.ReferenceFacet',
            Target: '@UI.FieldGroup#generalInformation'        

        },
        {
            $Type : 'UI.ReferenceFacet',
            Label : 'contact',
            ID    : 'Contact',
            Target: 'contact/@UI.LineItem#Contact',

        },
  
     

    ], 
        UI.FieldGroup #generalInformation: {

        $Type: 'UI.FieldGroupType',
        Data : [
            {   
                Label : 'Cusomer Name',
                Value:  customer_name,
                
            },
            {
                Label : 'CRM ID',
                Value:   crmid
            },  
            {
                Label : 'Service Contract',
                Value:   service_contract
            }, 
            {
                Label : 'Opportunity ID',
                Value: opportunityID
            },
            {
                Label : 'Requestor Name',
                Value: req_name
            }, 
             {
                Label : 'Requestor Email',
                Value: req_email,
                
                
            },  
            {
                Label : 'Region',
                Value: region
                
            },  
            {
                Label : 'Rise Customer',
                Value: rise
                
            },  
            {
                Label : 'Package',
                Value: package
                
            },  
            {
                Label : 'S/4HANA System Version',
                Value: version
                
            },  
            {
                Label : 'Preferred Scope Option',
                Value: scope_option
                
            }
            ,  
            {
                Label : 'AI Factory ID',
                Value: factory_id
                
            }
           

                     
        
        ],
    },    
);

annotate RequestService.Contact with @(UI.LineItem #Contact: [
    {Value: type_code,Label: 'Contact Type' ,![@HTML5.CssDefaults]: {width:'auto'}},
    {Value: firstName,![@HTML5.CssDefaults]: {width:'auto'}},
    {Value: lastName,![@HTML5.CssDefaults]: {width:'auto'}},
    {Value: email,![@HTML5.CssDefaults]: {width:'auto'}},

]);

annotate RequestService.Contact with {
    type @(
        Common.ValueList               : {
            $Type         : 'Common.ValueListType',
            CollectionPath: 'ContactType',
            Parameters    : [{
                $Type            : 'Common.ValueListParameterInOut',
                LocalDataProperty: type_code,
                ValueListProperty: 'code',
            }, ],
            Label         : 'Contact Type',
        },
        Common.ValueListWithFixedValues: true
    )
};

annotate RequestService.ContactType with {
    code @Common.Text:  {
        $value                : name,
        ![@UI.TextArrangement]: #TextOnly,
    }
};







  
















