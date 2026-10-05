import fs from 'node:fs/promises'
import Ajv2020 from 'ajv/dist/2020.js'
import addFormats from 'ajv-formats'

const ajv = new Ajv2020({ allErrors: true })
addFormats(ajv)

async function readJson(path) {
  const text = await fs.readFile(path, 'utf8')
  return JSON.parse(text)
}

async function validateSample(schemaPath, samplePath) {
  const schema = await readJson(schemaPath)
  const sample = await readJson(samplePath)
  const validate = ajv.compile(schema)

  if (!validate(sample)) {
    console.error(`${samplePath} failed validation`)
    console.error(validate.errors)
    process.exitCode = 1
    return
  }

  console.log(`${samplePath} is valid`)
}

await validateSample(
  'schemas/current-manifest.schema.json',
  'samples/current.json',
)

await validateSample(
  'schemas/archive-manifest.schema.json',
  'samples/archive.json',
)