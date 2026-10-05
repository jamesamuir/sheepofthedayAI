<script setup lang="ts">
import { storeToRefs } from 'pinia'
import { onMounted } from 'vue'
import ArchiveSheep from './components/ArchiveSheep.vue'
import FeaturedSheep from './components/FeaturedSheep.vue'
import { useSheepGalleryStore } from './stores/sheepGallery'

const sheepGallery = useSheepGalleryStore()
const { archive, errorMessage, isLoading, today } = storeToRefs(sheepGallery)

onMounted(() => {
  void sheepGallery.loadGallery()
})
</script>

<template>
  <main class="shell">
    <section class="today-section" aria-labelledby="today-heading">
      <p class="eyebrow">Sheep of the Day</p>
      <h1 id="today-heading">Today's sheep</h1>
      <p v-if="isLoading" class="status-message">Consulting the pasture records...</p>
      <p v-else-if="errorMessage" class="status-message status-message-error" role="alert">
        {{ errorMessage }}
      </p>
      <FeaturedSheep v-else-if="today" :sheep="today" />
      <p v-else class="status-message">No sheep has wandered into the archive yet.</p>
    </section>

    <section
      v-if="!isLoading && !errorMessage"
      class="archive-section"
      aria-labelledby="archive-heading"
    >
      <div class="section-heading">
        <p class="eyebrow">Archive</p>
        <h2 id="archive-heading">Previous sheep sightings</h2>
      </div>
      <ArchiveSheep v-if="archive.length > 0" :sheep="archive" />
      <p v-else class="status-message">The archive is still waiting for its first sheep.</p>
    </section>
  </main>
</template>
