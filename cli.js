#!/usr/bin/env node
import {compact} from './core.js'
try {
 let json=''
 process.stdin.setEncoding('utf8')
 for await(const part of process.stdin){json+=part;if(json.length>65536)throw Error('Input too large')}
 const {output,...stats}=compact(json)
 console.log(output)
 console.error(JSON.stringify(stats))
}catch(e){console.error(e.message);process.exitCode=1}
