using { 
  com.sap.joule.activation.customerConfiguration.Requests as CustomerRequests,
  com.sap.joule.activation.customerConfiguration.master.Questions as MasterQuestions,
   com.sap.joule.activation.customerConfiguration.response as CustomerResponse,
   com.sap.joule.activation.customerConfiguration.quesresponse as quesresponse
  
 } from '../../db/model';


 service RequestService {

    annotate Requests with @odata.draft.enabled
                        @UI.UpdateHidden: true;

    @Capabilities: {DeleteRestrictions.Deletable: false}
    entity Requests as projection on CustomerRequests
            actions{
                   action updateResponse(ID:String, questions: array of quesresponse) returns String;

            }  
           
   
    entity Questions as projection on MasterQuestions
    entity Response as projection on CustomerResponse


    

    

 
 }
