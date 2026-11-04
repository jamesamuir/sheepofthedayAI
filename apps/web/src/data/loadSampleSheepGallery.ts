import { sheepArchive, todaySheep } from './sampleSheep'
import type {Sheep} from '../models/sheep'

export type SheepGallery = {
  today: Sheep | null
  archive: Sheep[]
}

export async function loadSampleSheepGallery(): Promise<SheepGallery> {
  return {
    today: todaySheep,
    archive: sheepArchive,
  }
}
