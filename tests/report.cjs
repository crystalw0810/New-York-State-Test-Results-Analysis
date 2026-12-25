// Exercise the bundled script with a minimal DOM in Node, without a web server.
const assert=require('node:assert/strict'),fs=require('node:fs'),vm=require('node:vm');
const html=fs.readFileSync('docs/index.html','utf8');
const fields={},buttons=['ELA','Math'].map(textContent=>({textContent,setAttribute(){}}));
const get=id=>fields[id]??={value:50};
const document={getElementById:get,querySelectorAll:q=>q==='button'?buttons:[get('r0'),get('r1')]};
vm.runInNewContext(html.split('<script>')[1].split('</script>')[0],{document});
for (const [i,gap] of [[0,'27.4'],[1,'27.5']]){
  buttons[i].onclick();
  assert(get('lead').textContent.includes(gap));
  assert(get('groups').innerHTML.includes('—'));
  for(const n of [0,100]){
    get('r0').value=get('r1').value=n;
    get('r0').oninput();
    const rates=get('scenario').innerHTML.match(/\d+\.\d%/g);
    assert.deepEqual(rates,[[['68.0%','40.6%'],['92.5%','92.6%']],[['67.1%','39.2%'],['90.8%','90.3%']]][i][n/100]);
  }
}
console.log('Both subjects and slider endpoints verified.');
