import {PGlite} from '@electric-sql/pglite'
import fs from 'node:fs'
const db=new PGlite()
const sql=fs.readdirSync('sql').filter(x=>x.endsWith('.sql')).sort()
for(const file of sql){
 await db.exec(fs.readFileSync('sql/'+file,'utf8'))
 if(file.startsWith('01')) for(const t of ['scores','events']){
   await db.exec(`COPY ${t} FROM '/dev/blob' WITH (FORMAT CSV, HEADER true)`,{blob:new Blob([fs.readFileSync('work/'+t+'.csv')])})
 }
}
for(const t of ['audit','readiness','transitions','opportunity','timing','sessions','outcomes','experience','coverage','calibration']){
 const out=await db.exec(`COPY (select * from ${t}) TO '/dev/blob' WITH (FORMAT CSV, HEADER true)`)
 fs.writeFileSync((t==='sessions'?'work':'reports')+'/'+t+'.csv',Buffer.from(await out[0].blob.arrayBuffer()))
}
console.log((await db.query('select version()')).rows)
await db.close()
