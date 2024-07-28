const cds = require('@sap/cds');


module.exports = cds.service.impl(async function() {

const {

    Requests
} = this.entities

this.on('updateResponse' , async (req) => {

    
      answers = []
       const {ID,questions}  = req.data;    
    //    for(let i =0; i<questions.length; i++) {
    //     let tempQuestion = {};
    //     tempQuestion.question = {         
    //         ID : questions[i].ID          
    //     }
    //     tempQuestion.answer = "sample answer";
    //     answers.push(tempQuestion);
    //   }
      let odata = {
        ID : ID,
        responses : questions
      }       

      await UPDATE(Requests)
      .set(odata)
      .where({ ID: ID });

});


});