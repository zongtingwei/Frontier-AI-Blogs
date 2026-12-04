let extractor=null;
self.onmessage=async({data})=>{
 try{
  if(!extractor){self.postMessage({type:'loading'});const {pipeline,env}=await import('https://cdn.jsdelivr.net/npm/@huggingface/transformers@3.8.1');env.allowLocalModels=false;env.backends.onnx.wasm.numThreads=1;extractor=await pipeline('feature-extraction','Xenova/paraphrase-multilingual-MiniLM-L12-v2',{dtype:'q8',device:'wasm'});}
  const result=await extractor(data.query,{pooling:'mean',normalize:true});self.postMessage({type:'result',requestId:data.requestId,vector:Array.from(result.data)});
 }catch(e){self.postMessage({type:'error',requestId:data.requestId,message:e.message});extractor=null;}
};
