const cds = require("@sap/cds");
module.exports = cds.service.impl(async function () {
    const {
      Idea } = this.entities;
    this.before("CREATE", Idea, async (req) =>{

    
      const vectorplugin = await cds.connect.to("cap-llm-plugin");
      const embeddingModelConfig = cds.env.requires["gen-ai-hub"]["text-embedding-3-large"];
      const embeddingGenResp = await vectorplugin.getEmbeddingWithConfig(embeddingModelConfig, "idea for discovery workshop");
      const vector_embedding = embeddingGenResp?.data[0]?.embedding;
      console.log(vector_embedding);
   


    });


    } ) ; 