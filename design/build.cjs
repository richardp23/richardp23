const {chromium} = require('playwright-core')
const sharp = require('sharp')
const fs = require('node:fs')
process.chdir(__dirname)

async function build() {
  const browser = await chromium.launch(process.env.BROWSER_PATH
    ? {executablePath: process.env.BROWSER_PATH}
    : {channel: process.env.BROWSER_CHANNEL || 'msedge'})
  try {
    const scene = 'data:image/png;base64,' + fs.readFileSync('scene4.png').toString('base64')
    for (const mobile of [false, true]) {
      const width = mobile ? 960 : 2400
      const height = width * 280 / 1200
      const page = await browser.newPage({viewport: {width, height}})
      const letters = fs.readFileSync(mobile ? 'letters1.txt' : 'letters0.txt','utf8')
      const css = fs.readFileSync('blend.css','utf8')
      await page.setContent(`<!doctype html><style>${css}</style>
        <body class="${mobile ? 'mobile' : ''}">
        <svg style="width:0;height:0">
          <filter id="soft" x="-50%" width="200%">
            <feGaussianBlur stdDeviation="${width * .044} ${width * .01264}"/>
          </filter>
        </svg>
        <img class="extension" src="${scene}"><img class="art" src="${scene}">
        <div></div><svg viewBox="0 0 1200 280">${letters}</svg></body>`)
      await page.evaluate(() => Promise.all([...document.images].map(i => i.decode())))
      const png = await page.screenshot()
      const file = mobile ? '../assets/mobile.webp' : '../assets/banner.webp'
      const result = await sharp(png).webp({lossless:true}).toFile(file)
      console.log(file, result.width, result.height, result.size)
      await page.close()
    }
  } finally { await browser.close() }
}
build().catch(e => {console.error(e); process.exitCode = 1})
