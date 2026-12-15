const fs=require('fs');
const s=fs.readFileSync(__dirname+'/src/app.original.js','utf8');
const cut=(a,b)=>{const i=s.indexOf(a);const j=s.indexOf(b,i);if(i<0||j<0)throw new Error('marker '+a+' / '+b);return s.slice(i,j)};
let code='';
code+=cut('const fr = {','const indonesian')+'\n';
code+=cut('const descriptions={','const english=')+'\n';
code+=cut('const treatments=[','const faqs')+'\n';
code+=cut('const faqs = [','const russianFaqs')+'\n';
code+=cut('const addOns = [','function wireLinks')+'\n';
// faqs.push for payment is located between indonesianFaqs and addOns; include it
const pushStart=s.indexOf('faqs.push([');
const pushEnd=s.indexOf('indonesianFaqs.push([');
code+=s.slice(pushStart,pushEnd)+'\n';
const fn=new Function(code.replace(/\bconst /g,'var ')+';return {fr,descriptions,treatments,faqs,addOns}');
const out=fn();
fs.writeFileSync(__dirname+'/data.json',JSON.stringify(out,null,1));
console.log(Object.keys(out),out.treatments.length,out.faqs.length,out.addOns.length);
