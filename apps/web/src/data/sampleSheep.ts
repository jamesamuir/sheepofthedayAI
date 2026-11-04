import { archiveManifest, currentManifest } from './sampleManifests'
import type {Sheep} from "../models/sheep"
export const todaySheep: Sheep = {
  date: currentManifest.sheep.date,
  title: currentManifest.sheep.title,
  imageUrl: currentManifest.sheep.imageUrl,
  alt: currentManifest.sheep.alt,
  traits: Object.values(currentManifest.sheep.traits),
  aiGenerated: currentManifest.sheep.aiGenerated,
}

export const sheepArchive: Sheep[] = archiveManifest.items.map((item) => ({
  date: item.date,
  title: item.title,
  imageUrl: item.imageUrl,
  alt: item.alt,
  traits: [],
  aiGenerated: item.aiGenerated,
}))