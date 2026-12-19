// Node + Playwright. The walk is loaded from disk without network access.
// node OldMainSelfTest.cjs [Walk.html] [report-directory] [--strict]
// The default exit status covers regressions. --strict also fails on the
// known projection at 018. A visual check is still necessary in both modes.
'use strict'
const assert = require('node:assert/strict')
const fs = require('node:fs')
const path = require('node:path')
const {pathToFileURL} = require('node:url')
const {gunzipSync} = require('node:zlib')
const {chromium} = require('playwright')
const argv = process.argv.slice(2)
const strict = argv.includes('--strict')
const [walk, output] = argv.filter(a => a !== '--strict')
const file = path.resolve(walk || path.join(__dirname, '../Walk.html'))
const dir = path.resolve(output || path.join(__dirname, '../checks'))

// Read the mesh data in the file being played, not a second export. The
// renderer merges the named groups and releases their source arrays on load.
function section018() {
  const html = fs.readFileSync(file, 'utf8')
  const payload = /<script id="db"[^>]*>([^<]+)<\/script>/.exec(html)
  assert(payload, 'No game data in this file')
  const {clay, foyer} = JSON.parse(gunzipSync(Buffer.from(payload[1], 'base64')))
  // Both meshes use local x, west negative. At the top of the flight measure
  // the outside edge of each surface where it crosses the center of the stair.
  const stair = foyer.meshes.find(([label, material]) =>
    label === 'Level B | 018 outside stair' && material === 'paper')
  assert(stair, '018 stair mesh missing or renamed')
  const points = []
  for (let i = 0; i < stair[2].length; i += 3) points.push(stair[2].slice(i, i + 3))
  const z = points.map(p => p[1])
  const center = (Math.min(...z) + Math.max(...z)) / 2
  function section(vertices, triangles, z) {
    const xs = []
    for (const tri of triangles) {
      for (let i = 0; i < 3; i++) {
        const [a, b] = vertices[tri[i]], [c, d] = vertices[tri[(i + 1) % 3]]
        if (Math.min(b, d) <= z && z <= Math.max(b, d) && b !== d) {
          xs.push(a + (c - a) * ((z - b) / (d - b)))
        }
      }
    }
    assert(xs.length, 'No cross section at 018')
    return Math.min(...xs)
  }
  const faces = []
  for (let j = 0; j < stair[4].length; j += 3) faces.push(stair[4].slice(j, j + 3))
  const stairEdge = section(points, faces, center)
  const masked = new Set(foyer.remove.A)
  let index = 0, terraceEdge
  for (const [name, [verts, triangles]] of Object.entries(clay.A)) {
    if (name === 'Terrace • Landing') {
      terraceEdge = section(verts, triangles.filter((_, i) => !masked.has(index + i)), center + foyer.origin)
    }
    index += triangles.length
  }
  assert(Number.isFinite(terraceEdge), 'West terrace mesh missing or renamed')
  const mm = v => Math.round(v * 1000)
  const projection = mm(terraceEdge - stairEdge)
  return {
    measurement: 'Distance the stair slab extends west of the terrace deck at its centerline, in model millimeters.',
    terraceEdgeX: mm(terraceEdge), stairEdgeX: mm(stairEdge), projection,
    status: projection > 1 ? 'OPEN' : 'REVIEW',
    caveat: 'The user spotted the exposed white enclosure. A change in this offset alone cannot establish the correct exit shape.'
  }
}

// Check the particular openings implicated by sheets 9 and 10. The original
// and repaired versions had the same total door count on the fourth floor.
function openings() {
  const e = window.explore
  const floor = e.data.foyer.upper['4']
  const along = (a, b, z) => floor.doors.filter(([x, y, dx]) =>
    x > a && x < b && Math.abs(y - z) < .02 && dx === 0).map(([x]) => x).sort((a, b) => a - b)
  return {
    total: floor.doors.length,
    corridorBy404: along(11.33, 26, 3.08),
    bayBy416: along(-17.5, -16.14, .32),
    wall417to419: along(-34.05, -27.78, 5.57),
    wallBlocksMovement: e.omBlock(-29.02, 5.57, floor.floor)
  }
}

// Do not substitute a direct read of the floor variable for opening the map.
async function maps(page) {
  const labels = []
  for (const [view, name] of [['om018', 'Basement'], ['foyer', 'Floor 1'], ['omGap', 'Floor 2'],
      ['omHalf', '2–3 · Landing'], ['om308', 'Floor 3'], ['om419', 'Floor 4'], ['omDeck', 'Tower deck']]) {
    await page.evaluate(view => { explore.omAim(view); explore.draw(.01) }, view)
    await page.keyboard.press('m')
    const result = await page.evaluate(() => {
      const get = id => document.getElementById(id)
      const [x, z] = explore.omLocal()
      const transforms = get('omHereMark').transform.baseVal
      const {e, f} = transforms.getItem(0).matrix
      const v = get('omPlot').viewBox.baseVal
      return {
        label: get('omLevel').textContent,
        visible: !get('omMapSheet').hidden && get('omDrawing').childElementCount >= 4 &&
          e >= v.x && e <= v.x + v.width && f >= v.y && f <= v.y + v.height,
        error: Math.hypot(x - e, z - f),
        heading: Math.cos(transforms.getItem(1).angle * Math.PI / 180 - explore.p.t + explore.oldA - Math.PI / 2)
      }
    })
    assert(result.label.includes(name) && result.visible && result.error < .01 && result.heading > .999,
      view + ' map ' + JSON.stringify(result))
    labels.push(name)
    await page.keyboard.press('m')
    assert(await page.locator('#omMapSheet').isHidden(), 'M should close the map')
  }
  return labels
}

async function views(page) {
  const shots = {
    'OldMain018-inside.jpg': [-31.02, 15.81, -3.347, -Math.PI / 2, .06, 70],
    'OldMain018-outside.jpg': [-39.2, 17.04, -2.21, 1.22, -.23, 59]
  }
  for (const [name, position] of Object.entries(shots)) {
    const image = await page.evaluate(position => {
      const e = window.explore
      e.omViews.audit018 = ['018 review', ...position]
      e.omAim('audit018')
      e.omTick(.5)
      e.draw(.01)
      return e.renderer.domElement.toDataURL('image/jpeg', .93)
    }, position)
    assert(image.startsWith('data:image/jpeg;base64,'), 'No review image for ' + name)
    fs.writeFileSync(path.join(dir, name), Buffer.from(image.split(',')[1], 'base64'))
  }
  return Object.keys(shots)
}

async function main() {
  fs.mkdirSync(dir, {recursive: true})
  const clearance = section018()
  console.log('018 slab beyond deck edge (mm):', clearance.projection, clearance.status)
  const browser = await chromium.launch({
    headless: true, executablePath: process.env.EDGE_PATH || undefined,
    args: ['--disable-background-networking', '--no-first-run', '--enable-unsafe-swiftshader']
  })
  try {
    const page = await browser.newPage({viewport: {width: 960, height: 720}, offline: true})
    const errors = []
    page.on('pageerror', error => errors.push(error.message))
    page.on('console', msg => { if (msg.type() === 'error') errors.push(msg.text()) })
    await page.goto(pathToFileURL(file).href + '#check', {waitUntil: 'domcontentloaded', timeout: 120000})
    await page.waitForFunction(() => window.explore?.om?.root, null, {timeout: 90000})
    const run = script => require('./' + script + '.cjs')(page)
    const level = await run('LevelRoutes')
    const basement = await run('CellarCheck')
    const exit = await run('BECheck')
    const sides = await run('BSTest')
    const cross = await run('SideCheck')
    const rooms = await run('RoomCheck')
    const roof = await run('RoofCheck')
    assert.equal(level.doors, 161)
    assert.equal(basement.trips, 36)
    assert.equal(exit.count, 18)
    assert.equal(sides.trips, 12)
    assert.equal(cross.result.length, 12)
    assert.equal(rooms.ok.length, 732)
    const floor4 = await page.evaluate(openings)
    assert.equal(floor4.total, 49)
    assert.deepEqual(floor4.corridorBy404, [13.54, 16.41, 19.91, 24.93])
    assert.deepEqual(floor4.bayBy416, [-16.84])
    assert.deepEqual(floor4.wall417to419, [])
    assert(floor4.wallBlocksMovement)
    const mapLabels = await maps(page)
    const images = await views(page)
    assert.deepEqual(errors, [])
    const report = {
      scope: 'Old Main game regression checks. Counts describe simulated movement and the current model only.',
      movement: {
        status: 'PASS',
        stairRoundTripsFromGalleryAndWings: level.climbs,
        basementToFirstFloorRoundTrips: sides.trips,
        basementRouteRoundTrips: basement.trips,
        separate018RoundTripsReachingPath: exit.count,
        throughBothSideEntrances: cross.result.length,
        doorsOnFloors1and2: rooms.thresholds.length,
        doorRoundTripsOnFloors1and2: rooms.ok.length,
        jumpsAtDoorwaysOnFloors1and2: rooms.thresholds.length,
        doorsOnB3and4: level.doors, doorRoundTripsOnB3and4: level.doorTrips,
        roofCeilingAndShortcutAssertions: roof.checks
      },
      fourthFloorDoorChecks: floor4,
      mapLabelsAndMarkers: mapLabels,
      exterior018: {...clearance, images},
      review: 'Compare the inside and outside views. Check the white enclosure, landing and path from both sides. Confirm against independent photos before accepting the shape.'
    }
    fs.writeFileSync(path.join(dir, 'OldMain.json'), JSON.stringify(report, null, 2) + '\n')
    console.log('Movement, selected doors and maps passed. Check the 018 exterior images separately.')
    if (clearance.projection > 375) throw Error('018 projection increased beyond the known issue')
    if (strict && clearance.status === 'OPEN') throw Error('018 exterior remains open for review')
  } finally {
    await browser.close()
  }
}
main().catch(err => { console.error(err); process.exitCode = 1 })
