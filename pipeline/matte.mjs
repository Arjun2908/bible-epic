// Frees painted figures from the plain ground of their character sheets; no account, no upload. npm i @imgly/background-removal-node; node matte.mjs X.png ... -> X.cut.png (see scene.py). Run it where node_modules lies. About 10 s a picture.
import {segmentForeground,removeBackground} from '@imgly/background-removal-node'; import fs from 'fs';
for (const f of process.argv.slice(2)) { const b=await removeBackground('file://'+f,{model:'medium',output:{format:'image/png'}}); fs.writeFileSync(f.replace(/\.(png|jpg)$/,'.cut.png'),Buffer.from(await b.arrayBuffer())); console.log(f); }
