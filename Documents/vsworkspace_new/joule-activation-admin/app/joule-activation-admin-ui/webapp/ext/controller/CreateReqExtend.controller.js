

sap.ui.define(
	['sap/ui/core/mvc/ControllerExtension',
	'sap/m/MessageToast',
	"sap/ui/model/json/JSONModel"

	], 

	function (ControllerExtension, MessageToast,JSONModel) {
	'use strict';
	
	async function updateResponse(ExtensionAPI,contextData,reqID,eFlow){

		let oModel = eFlow.getView().getModel("localmodel")
		let parameters = oModel?.oData;
		let ID = reqID;
		let response = []
		

		for(let i=0; i<parameters.length ; i++){
		   let question  = {}	
          let tempques = {	
			ID: parameters[i].ID,
			questId : parameters[i].questId,
			question:  parameters[i].content,	
			type: parameters[i].type,
			selectedIndex:parameters[i].selectedIndex
		  }
           
		  question.question = tempques;
		  question.answer =  parameters[i].answer
          response.push(question);

		}
            

		const reqParam = [
			{name : "ID", value : ID},
			{name : "questions" , value : response}

		]
		
		return new Promise( function (resolve, reject) {
			ExtensionAPI.editFlow.invokeAction("Service.updateResponse",
				{
				  contexts: contextData,
				  parameterValues:reqParam,
				  skipParameterDialog: true,
				  invocationGrouping: true
				  
				}
			  ).then(function (oContext) {
				const responseData = oContext?.value ?? oContext?.getObject()?.value ?? oContext?.getObject();
				resolve(responseData);
			  }).catch(error => {
				reject(error);
			  });
			});

		}

	return ControllerExtension.extend('jouleactivationadminui.ext.controller.CreateReqExtend', {
		// this section allows to extend lifecycle hooks or hooks provided by Fiori elements
		

		override: {
			/**
             * Called when a controller is instantiated and its View controls (if available) are already created.
             * Can be used to modify the View before it is displayed, to bind event handlers and do other one-time initialization.
             * @memberOf jouleactivationadminui.ext.controller.CreateReqExtend
             */
			onInit: function () {
				// you can access the Fiori elements extensionAPI via this.base.getExtensionAPI
			//	var oModel = this.base.getExtensionAPI().getModel();
			    // var oModel = this.base.getAppComponent().getModel();
				// var sEntityPath = "Questions"
				// var that = this;
				// oModel.read(sEntityPath, {
				// 	success: function (oData) {
				// 		// Create a local JSON model with the fetched data
				// 		var oJSONModel = new JSONModel();
				// 		oJSONModel.setData(oData);
	
				// 		// Set the JSON model to the view
				// 		that.getView().setModel(oJSONModel, "localModel");
				// 	},
				// 	error: function (oError) {
				// 		// Handle error
				// 		console.error("Failed to fetch data from OData model:", oError);
				// 	}
				// });				
  


			},
			editFlow: {

				onAfterCreate: function (mParameters) {
					return MessageToast.show("Create successful. ID of new Child Entity: " + mParameters.context.getObject().ID);
				},
				onAfterSave:  function (mParameters) {
					//
					mParameters.context.refresh();
					//asynchronous access to complete data the context points to
				   
					mParameters.context.requestObject().then(async (contextData) => {
                      const resp = await updateResponse(this?.base?.getExtensionAPI(),mParameters.context, contextData.ID, this?.base?.editFlow);

						return MessageToast.show(
							"Save successful. Number of data entries in context: " + resp
						);
					});
				},
				

			},

			routing: {
				onAfterBinding: async function (oBindingContext, mParameters) {
                     var oModel = this.base.getExtensionAPI().getModel(); 
					 var sEntityPath = "/Questions";
					 if(oBindingContext){
						console.log("Binding Context Set");
						const oModel = oBindingContext.getModel();
						const oBinding = oModel.bindList(sEntityPath, null, [], []);
						const oContext = await oBinding.requestContexts();
						const oData = oContext.map(oContext => oContext.getObject());
                        oData.forEach(quest => {
							quest.selectedIndex = 0;
							quest.answer = "";
						})
						console.log(JSON.stringify(oData));
						var oJSONModel = new JSONModel();
						oJSONModel.setData(oData);
						this.getView().setModel(oJSONModel, "localmodel");

					 }         			 
					
				}		
				}



		}
	});

})