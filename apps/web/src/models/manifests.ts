export type CurrentManifest = {
  sheep: {
    date: string
    title: string
    imageUrl: string
    alt: string
    traits: Record<string, string>
    aiGenerated: true
  }
}

export type ArchiveManifest = {
  items: Array<{
    date: string
    title: string
    imageUrl: string
    alt: string
    aiGenerated: true
  }>
}