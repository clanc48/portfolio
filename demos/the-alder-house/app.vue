<script setup lang="ts">
const schema={"@context":"https://schema.org","@type":"Hotel","name":"The Alder House","description":"Portfolio demo boutique hotel.","url":"https://example.com/"};
useHead({
  link:[{rel:'icon',href:'/media/brand/favicon.svg',type:'image/svg+xml'}],
  meta:[{name:'description',content:'Portfolio-demo boutique hotel focused on quiet rooms, local experiences, and thoughtful hospitality.'}],
  script:[{type:'application/ld+json',innerHTML:JSON.stringify(schema)}]
})
</script>
<template>
  <div>
    <a class="skipLink" href="#main">Skip to content</a>
    <header class="header container">
      <NuxtLink class="brand" to="/" aria-label="The Alder House home"><img class="brand-lockup" src="/media/brand/wordmark.svg" alt="The Alder House" width="520" height="100" /></NuxtLink>
      <nav class="nav" aria-label="Primary"><NuxtLink to="/rooms">Rooms</NuxtLink><NuxtLink to="/experiences">Experiences</NuxtLink><NuxtLink to="/journal">Journal</NuxtLink></nav>
      <NuxtLink class="button" to="/book">Book your stay</NuxtLink>
    </header>
    <main id="main"><NuxtPage/></main>
    <footer class="footer"><div class="container footerGrid"><div><strong>The Alder House</strong><p>Stay. Explore. Unwind.</p></div><div>Portfolio demo · not a real hotel</div></div></footer>
  </div>
</template>
