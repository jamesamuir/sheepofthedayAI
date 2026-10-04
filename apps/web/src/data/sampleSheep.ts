export type Sheep = {
  date: string
  title: string
  imageUrl: string
  alt: string
  traits: string[]
  aiGenerated: true
}

export const sheepArchive: Sheep[] = [
  {
    date: '2026-10-04',
    title: 'Mabel Consults the Moon Map',
    imageUrl: '/sample-sheep.svg',
    alt: 'AI-generated storybook illustration of a sheep wearing a tiny cloak and studying a moon map.',
    traits: ['cozy storybook', 'moonlit meadow', 'tiny cloak', 'suspiciously scholarly'],
    aiGenerated: true,
  },
  {
    date: '2026-10-03',
    title: 'Barnaby Discovers Static Electricity',
    imageUrl: '/sample-sheep.svg',
    alt: 'AI-generated whimsical sheep with very fluffy wool standing in a cozy barn.',
    traits: ['weird internet artifact', 'barn', 'astonished', 'extra fluffy'],
    aiGenerated: true,
  },
]

export const todaySheep = sheepArchive[0]