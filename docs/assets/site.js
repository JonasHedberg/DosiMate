'use strict';
// Local-only filtering. No network requests, persistence, cookies or analytics.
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
