<script lang="ts" setup>
import type { Sheep } from '../data/sampleSheep'

defineProps<{
  sheep: Sheep
}>()
</script>

<template>
  <article class="featured-sheep">
    <div class="featured-image-wrap">
      <img class="featured-image" :src="sheep.imageUrl" :alt="sheep.alt" />
    </div>

    <div class="featured-copy">
      <p class="sheep-date">{{ sheep.date }}</p>
      <h2>{{ sheep.title }}</h2>
      <p class="ai-label">AI-generated daily sheep</p>

      <ul class="trait-list" aria-label="Selected sheep traits">
        <li v-for="trait in sheep.traits" :key="trait">
          {{ trait }}
        </li>
      </ul>
    </div>
  </article>
</template>
