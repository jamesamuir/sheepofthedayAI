import type { Sheep } from "../models/sheep"
import type { CurrentManifest, ArchiveManifest } from "../models/manifests"

export type SheepGallery = {
  today: Sheep | null
  archive: Sheep[]
}

export async function loadSheepGallery(): Promise<SheepGallery>{
    return {
        today: await loadCurrentSheep(),
        archive: await loadArchiveSheep()
    }
}

export async function loadCurrentSheep(): Promise<Sheep> {
    const response = await fetch('/manifests/current.json')
    if (!response.ok){
        throw new Error('current.json not found');
    }

    const currentManifest: CurrentManifest = await response.json()
    return {
      date: currentManifest.sheep.date,
      title: currentManifest.sheep.title,
      imageUrl: currentManifest.sheep.imageUrl,
      alt: currentManifest.sheep.alt,
      traits: Object.values(currentManifest.sheep.traits),
      aiGenerated: currentManifest.sheep.aiGenerated,
    }
    
}

export async function loadArchiveSheep(): Promise<Sheep[]> {
    const response = await fetch('/manifests/archive.json')
    if (!response.ok){
        throw new Error('archive.json not found');
    }

    const archiveManifest: ArchiveManifest = await response.json();

    return archiveManifest.items.map((item) => ({
        date: item.date,
        title: item.title,
        imageUrl: item.imageUrl,
        alt: item.alt,
        traits: [],
        aiGenerated: item.aiGenerated,
    }))
}