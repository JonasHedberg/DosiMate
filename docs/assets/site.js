'use strict';
// Local-only behaviour: help filtering and reveal-on-scroll. No network requests, cookies or analytics.
const input = document.querySelector('#help-search');
if (input) {
    const cards = [...document.querySelectorAll('[data-search]')];
    const empty = document.querySelector('#no-results');
    input.addEventListener('input', () => {
        const words = input.value.toLocaleLowerCase().trim().split(/\s+/u).filter(Boolean);
        let visible = 0;
        for (const card of cards) {
            const text = card.dataset.search.toLocaleLowerCase();
            card.hidden = !words.every(word => text.includes(word));
            if (!card.hidden) visible++;
        }
        empty.hidden = visible > 0;
    });
}

const revealItems = document.querySelectorAll('.reveal');
if ('IntersectionObserver' in window && revealItems.length) {
    const observer = new IntersectionObserver(entries => {
        for (const entry of entries) {
            if (entry.isIntersecting) {
                entry.target.classList.add('in');
                observer.unobserve(entry.target);
            }
        }
    }, { threshold: 0.12 });
    revealItems.forEach(item => observer.observe(item));
} else {
    revealItems.forEach(item => item.classList.add('in'));
}
