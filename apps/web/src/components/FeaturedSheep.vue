<script lang="ts" setup>
import { todaySheep } from '../data/sampleSheep'
</script>

<template>
  <article class="featured-sheep">
    <div class="featured-image-wrap">
      <img class="featured-image" :src="todaySheep.imageUrl" :alt="todaySheep.alt" />
    </div>

    <div class="featured-copy">
      <p class="sheep-date">{{ todaySheep.date }}</p>
      <h2>{{ todaySheep.title }}</h2>
      <p class="ai-label">AI-generated daily sheep</p>

      <ul class="trait-list" aria-label="Selected sheep traits">
        <li v-for="trait in todaySheep.traits" :key="trait">
          {{ trait }}
        </li>
      </ul>
    </div>
  </article>
</template>
