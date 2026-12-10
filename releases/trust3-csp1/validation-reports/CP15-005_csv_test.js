function safeCsvCell(v){let s=String(v??'');return /^(?:[\t\r\n]|[\s\u0000-\u001f\u007f\u200b-\u200f\u202a-\u202e\u2060-\u206f\ufeff]*[=+\-@＝＋－＠])/.test(s)?"'"+s:s}
function csvString(rows,numericColumns=[]){return rows.map((r,i)=>r.map((v,j)=>'"'+(i>0&&numericColumns.includes(j)&&/^-\d+(?:\.\d+)?$(?![\s\S])/.test(String(v))?String(v):safeCsvCell(v)).replace(/"/g,'""')+'"').join(',')).join('\r\n')}
const assert=require('node:assert/strict'); const tests=[];
function t(name,actual,expected){tests.push({name,actual,expected,passed:actual===expected});}
for(const v of ['=1+1','+1','-1','@SUM(1)','  =1','\tplain','\rplain','\nplain','\u200b=1','＝1'])t('prefix '+JSON.stringify(v),safeCsvCell(v),"'"+v);
t('ordinary text',safeCsvCell('ordinary'),'ordinary');t('null',safeCsvCell(null),'');t('quoted field',csvString([['a"b']]),'"a""b"');t('negative numeric column',csvString([['amount'],['-12.50']],[0]),'"amount"\r\n"-12.50"');t('negative text column',csvString([['amount'],['-12.50']]),'"amount"\r\n"\'-12.50"');t('formula in numeric column',csvString([['amount'],['-1+2']],[0]),'"amount"\r\n"\'-1+2"');
console.log(JSON.stringify({node:process.version,tests,passed:tests.filter(x=>x.passed).length,total:tests.length}));
