// Build a static-only deployment, excluding server code and original live QR links.
const fs=require('node:fs'), path=require('node:path');
const root=path.resolve(__dirname,'..'),out=path.join(root,'dist');
for(const item of ['index.html','assets','generated/pdf','generated/posters','generated/cards','CLICK_Exhibition_Slideshow_Final.pptx']){
 const dest=path.join(out,item);fs.mkdirSync(path.dirname(dest),{recursive:true});
 fs.cpSync(path.join(root,item),dest,{recursive:true});
}
