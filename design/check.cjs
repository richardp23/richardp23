const fs = require('node:fs')
const assert = require('node:assert/strict')
const {pathToFileURL} = require('node:url')
const {chromium} = require('playwright-core')
process.chdir(__dirname)

async function check() {
  const readme = fs.readFileSync('../README.md','utf8')
  const hero = readme.match(/<picture>[\s\S]*?<\/picture>/)[0]
  const badges = [...readme.matchAll(/!\[([^\]]+)\]\((assets\/[\w.-]+\.svg)\)/g)]
  assert(badges.length)
  const browser = await chromium.launch(process.env.BROWSER_PATH
    ? {executablePath:process.env.BROWSER_PATH}
    : {channel:process.env.BROWSER_CHANNEL || 'msedge'})
  try {
    const page = await browser.newPage()
    await page.goto(pathToFileURL('../README.md').href)
    await page.setContent('<style>body{margin:0}</style>'+hero+
      badges.map(([,alt,src])=>`<img alt="${alt}" src="${src}">`).join(' '))
    for (const width of [320,390,700,701,1440]) {
      await page.setViewportSize({width,height:900})
      const result = await page.evaluate(async () => {
        await new Promise(r=>requestAnimationFrame(()=>requestAnimationFrame(r)))
        await Promise.all([...document.images].map(i=>i.decode()))
        const first = document.images[0]
        return [first.naturalWidth,first.naturalHeight,document.body.scrollWidth,
          [...document.images].every(i=>i.alt && i.naturalWidth)]
      })
      assert.deepEqual(result, width<=700 ? [960,224,width,true] : [2400,560,width,true])
      console.log(width,'px passed')
    }
  } finally { await browser.close() }
}
check().catch(e=>{console.error(e);process.exitCode=1})
