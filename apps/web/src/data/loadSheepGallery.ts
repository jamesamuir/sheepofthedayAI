import { sheepArchive, todaySheep, type Sheep } from './sampleSheep'

export type SheepGallery = {
  today: Sheep | null
  archive: Sheep[]
}

export async function loadSheepGallery(): Promise<SheepGallery> {
  return {
    today: todaySheep,
    archive: sheepArchive,
  }
}
