import fs from 'fs';
const py = fs.readFileSync('build_lume_index.py', 'utf8');
const head = py.split('HEAD = """')[1].split('"""')[0];
const tail = py.split('TAIL = """')[1].split('"""')[0];
fs.writeFileSync('_head.html', head);
fs.writeFileSync('_tail.html', tail);
console.log('head', head.length, 'tail', tail.length);
