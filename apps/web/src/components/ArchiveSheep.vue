<script lang="ts" setup>
import { sheepArchive } from '../data/sampleSheep'
</script>

<template>
  <div class="archive-grid">
    <article v-for="sheep in sheepArchive" :key="sheep.date" class="archive-card">
      <img class="archive-image" :src="sheep.imageUrl" :alt="sheep.alt" loading="lazy" />
      <div class="archive-copy">
        <p class="sheep-date">{{ sheep.date }}</p>
        <h3>{{ sheep.title }}</h3>
        <p v-if="sheep.aiGenerated" class="ai-label">AI-generated</p>
      </div>
    </article>
  </div>
</template>
