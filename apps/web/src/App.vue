<script setup lang="ts">
import ArchiveSheep from './components/ArchiveSheep.vue'
import FeaturedSheep from './components/FeaturedSheep.vue'
</script>

<template>
  <main class="shell">
    <section class="today-section" aria-labelledby="today-heading">
      <p class="eyebrow">Sheep of the Day</p>
      <h1 id="today-heading">Today's sheep</h1>
      <FeaturedSheep />
    </section>

    <section class="archive-section" aria-labelledby="archive-heading">
      <div class="section-heading">
        <p class="eyebrow">Archive</p>
        <h2 id="archive-heading">Previous sheep sightings</h2>
      </div>
      <ArchiveSheep />
    </section>
  </main>
</template>
