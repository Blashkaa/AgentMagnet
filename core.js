export function compact(json){
 if(typeof json!=='string'||Buffer.byteLength(json)>65536) throw Error('Expected JSON text up to 65536 UTF-8 bytes')
 try{JSON.parse(json)}catch{throw Error('Invalid JSON')}
 const output=json.replace(/"(?:\\.|[^"\\])*"|\s+/gu,m=>m[0]==='"'?m:'')
 const before=Buffer.byteLength(json),after=Buffer.byteLength(output)
 return {output,before,after,saved:before-after}
}
