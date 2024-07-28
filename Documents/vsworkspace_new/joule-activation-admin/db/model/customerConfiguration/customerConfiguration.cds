namespace com.sap.joule.activation.customerConfiguration;

using { cuid , managed, sap.common.CodeList, Country} from '@sap/cds/common';

aspect address {
    street      : String(256);
    houseNumber : String(5);  
    country     : Country;     
    city        : String(50); 
    state       : String(256);
    telephone   : String(132);
    postCode    : String(10);  
}

entity Contact : cuid {
request     : Association to Requests;
type         : Association to one ContactType ;
firstName    : String(30)  ;
lastName     : String(30)  ;
email        : String(100) ;
}

entity ContactType : CodeList {
    key code : String(40);
}

entity Requests : cuid {
contact         :  Composition of many Contact 
                    on contact.request = $self;  
customer_name     : String(100)   @mandatory;
crmid             : String(10)    @mandatory;
opportunityID     : String(12);
req_name          : String(50)    @mandatory;    
req_email         : String(30)     @mandatory;   
region            : String(10)     @mandatory;    
service_contract  : String(10);
rise              : Boolean        @mandatory;      
package           : String(30);
version           : String(4);
status            : String(12);
scope_option      : String(30);
factory_id        : String(30);
factory_qualified : Boolean;
responses         : Composition of many response
                    on responses.request = $self;       
}


entity response : cuid {
        request : Association to Requests;
        question: Association to master.Questions;
        answer: String(100);
        selectanswer: Boolean;
}



context master {  
    entity Questions: managed ,cuid{
        questId: String(4);
        type: String(10) enum {
              text; radio; 
        };
        title : String(100);
        content: String (300);   
        selectedIndex : String(4);
    }    
}

type quesresponse : {
   
    question : question;
    answer   : String(300); 
};

type question {
    ID : String(40);
    questId: String(4);
    question: String (300); 
    type:String(10);
    selectedIndex : Integer;  
  

}















