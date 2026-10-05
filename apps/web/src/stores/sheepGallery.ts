import { defineStore } from 'pinia'
import { loadSheepGallery } from '../data/loadSheepGallery'
import type { Sheep } from '../data/sampleSheep'

type SheepGalleryState = {
  today: Sheep | null
  archive: Sheep[]
  isLoading: boolean
  errorMessage: string | null
  hasLoaded: boolean
}

export const useSheepGalleryStore = defineStore('sheepGallery', {
  state: (): SheepGalleryState => ({
    today: null,
    archive: [],
    isLoading: false,
    errorMessage: null,
    hasLoaded: false,
  }),
  actions: {
    async loadGallery() {
      if (this.isLoading) {
        return
      }

      this.isLoading = true
      this.errorMessage = null

      try {
        const gallery = await loadSheepGallery()

        this.today = gallery.today
        this.archive = gallery.archive
        this.hasLoaded = true
      } catch (error) {
        this.today = null
        this.archive = []
        this.errorMessage =
          error instanceof Error ? error.message : 'Unable to load the sheep gallery.'
      } finally {
        this.isLoading = false
      }
    },
  },
})
