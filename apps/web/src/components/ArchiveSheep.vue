<script lang="ts" setup>
import type { Sheep } from '../data/sampleSheep'

defineProps<{
  sheep: Sheep[]
}>()
</script>

<template>
  <div class="archive-grid">
    <article v-for="archiveSheep in sheep" :key="archiveSheep.date" class="archive-card">
      <img
        class="archive-image"
        :src="archiveSheep.imageUrl"
        :alt="archiveSheep.alt"
        loading="lazy"
      />
      <div class="archive-copy">
        <p class="sheep-date">{{ archiveSheep.date }}</p>
        <h3>{{ archiveSheep.title }}</h3>
        <p v-if="archiveSheep.aiGenerated" class="ai-label">AI-generated</p>
      </div>
    </article>
  </div>
</template>
