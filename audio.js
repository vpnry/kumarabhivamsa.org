/* ============================================================
   Sayadaw U Kumārābhivaṃsa — Audio Talks player
   Renders the audio collection grid and a global player bar.
   Audio streams directly from archive.org (CORS-enabled CDN).
   ============================================================ */

(function () {
    'use strict';

    const DATA = window.AUDIO_DATA || [];

    const IA_BASE = 'https://archive.org/download/';
    const LOCAL_IMG = './images/audio/';

    // ───── Utilities ─────
    const itemImg = (id) => LOCAL_IMG + id + '.jpg';
    const trackUrl = (id, f) => IA_BASE + id + '/' + encodeURIComponent(f);
    const esc = (s) => String(s).replace(/&/g, '&amp;').replace(/</g, '&lt;').replace(/>/g, '&gt;').replace(/"/g, '&quot;');
    const pad = (n) => String(n).padStart(2, '0');

    function fmtDur(s) {
        if (!s) return '0:00';
        s = Math.floor(s);
        const h = Math.floor(s / 3600);
        const m = Math.floor((s % 3600) / 60);
        const sec = String(s % 60).padStart(2, '0');
        return h ? h + ':' + pad(m) + ':' + sec : m + ':' + sec;
    }

    function fmtTotal(s) {
        if (!s) return '';
        const h = Math.floor(s / 3600);
        const m = Math.round((s % 3600) / 60);
        return h ? h + 'h ' + pad(m) + 'm' : m + 'm';
    }

    // ───── DOM references ─────
    const grid = document.getElementById('audio-grid');
    if (!grid) return;

    const audioEl = document.getElementById('audio-el');
    const bar = document.getElementById('audio-bar');
    const barThumb = document.getElementById('audio-bar-thumb');
    const barTitle = document.getElementById('audio-bar-title');
    const barSub = document.getElementById('audio-bar-sub');
    const barTime = document.getElementById('audio-bar-time');
    const barProg = document.getElementById('audio-bar-progress');
    const barSeek = document.getElementById('audio-bar-seek');
    const btnToggle = document.getElementById('audio-bar-toggle');
    const btnClose = document.getElementById('audio-bar-close');
    const icoPlay = document.getElementById('audio-ico-play');
    const icoPause = document.getElementById('audio-ico-pause');

    const rows = [];           // rows[ii][ti] -> { root, icoPlay, icoPause, eq }
    let current = null;        // { ii, ti }
    let openCard = null;       // { card, list, head }

    // ───── Render the collection grid ─────
    DATA.forEach(function (it, ii) {
        const card = document.createElement('article');
        card.className = 'audio-card bg-temple-50 rounded-2xl overflow-hidden shadow-sm border border-saffron-100 hover:shadow-md transition-shadow flex flex-col';

        // ── Header (click to expand the track list) ──
        const head = document.createElement('div');
        head.className = 'cursor-pointer group';
        head.setAttribute('role', 'button');
        head.setAttribute('tabindex', '0');
        head.setAttribute('aria-expanded', 'false');
        const TRACK_WORDS = {
            en: 'tracks', zh: '首', vi: 'bài', de: 'Titel', my: 'ပုဒ်', th: 'แทร็ก',
            si: 'දේශනා', ru: 'аудио', km: 'បទ', ne: 'अडियो', lo: 'ແທຣັກ', fr: 'pistes',
            id: 'rekaman', ko: '트랙', ja: 'トラック', hi: 'ऑडियो', pt: 'faixas',
            es: 'pistas', bn: 'ট্র্যাক', ta: 'பதிவுகள்'
        };
        const LISTEN_WORDS = {
            en: 'Listen on Archive.org', zh: '在 Archive.org 收听', vi: 'Nghe trên Archive.org',
            de: 'Auf Archive.org anhören', my: 'Archive.org တွင် နားဆင်ရန်', th: 'ฟังบน Archive.org',
            si: 'Archive.org හි ශ්‍රවණය කරන්න', ru: 'Слушать на Archive.org', km: 'ស្ដាប់លើ Archive.org',
            ne: 'Archive.org मा सुन्नुहोस्', lo: 'ຟັງໃນ Archive.org', fr: 'Écouter sur Archive.org',
            id: 'Dengarkan di Archive.org', ko: 'Archive.org에서 듣기', ja: 'Archive.org で聴く',
            hi: 'Archive.org पर सुनें', pt: 'Ouvir no Archive.org', es: 'Escuchar en Archive.org',
            bn: 'Archive.org-এ শুনুন', ta: 'Archive.org-இல் கேட்க'
        };
        const docLang = document.documentElement.lang || 'en';
        const trWord = TRACK_WORDS[docLang] || 'tracks';
        const listenText = LISTEN_WORDS[docLang] || 'Listen on Archive.org';

        head.innerHTML =
            '<div class="relative aspect-square overflow-hidden">' +
                '<img src="' + itemImg(it.id) + '" alt="' + esc(it.title) + '" loading="lazy"' +
                    ' class="w-full h-full object-cover transition-transform duration-500 group-hover:scale-105">' +
                '<div class="absolute inset-0 bg-gradient-to-t from-temple-900/70 via-temple-900/10 to-transparent"></div>' +
                '<span class="absolute top-3 left-3 bg-temple-900/75 backdrop-blur-sm text-white text-xs px-2.5 py-1 rounded-full flex items-center space-x-1.5">' +
                    '<i data-lucide="headphones" class="w-3.5 h-3.5"></i><span>' + it.n + ' ' + trWord + ' · ' + fmtTotal(it.total) + '</span>' +
                '</span>' +
                '<span class="audio-play-all absolute bottom-3 right-3 w-11 h-11 rounded-full bg-saffron-600 hover:bg-saffron-700 text-white flex items-center justify-center shadow-lg transition-transform group-hover:scale-110">' +
                    '<i data-lucide="play" class="w-5 h-5 ml-0.5"></i>' +
                '</span>' +
            '</div>' +
            '<div class="px-5 pt-4 pb-3 flex items-start justify-between gap-3">' +
                '<div class="min-w-0">' +
                    '<h4 class="font-serif text-lg font-medium text-temple-900 leading-snug">' + esc(it.title) + '</h4>' +
                    '<p class="text-xs text-gray-500 leading-relaxed mt-1">' + esc(it.blurb) + '</p>' +
                '</div>' +
                '<i data-lucide="chevron-down" class="audio-chev w-5 h-5 text-saffron-500 flex-shrink-0 mt-1 transition-transform duration-300"></i>' +
            '</div>';

        // ── Track list (collapsible) ──
        const list = document.createElement('div');
        list.className = 'audio-tracklist overflow-y-auto transition-[max-height] duration-500 ease-in-out';
        list.style.maxHeight = '0px';
        const ul = document.createElement('ul');
        ul.className = 'px-3 pb-3 pt-1 space-y-0.5';

        const itemRows = [];
        it.tracks.forEach(function (tr, ti) {
            const li = document.createElement('li');
            li.innerHTML =
                '<button class="audio-track group flex items-center gap-3 w-full px-2.5 py-1.5 rounded-lg text-left transition-colors hover:bg-saffron-100">' +
                    '<span class="audio-idx w-6 h-6 rounded-full bg-white border border-saffron-200 text-saffron-700 text-[10px] font-medium flex items-center justify-center flex-shrink-0">' + pad(ti + 1) + '</span>' +
                    '<span class="flex-1 min-w-0">' +
                        '<span class="block text-xs text-gray-700 truncate">' + esc(tr.t) + '</span>' +
                        '<span class="block text-[10px] text-gray-400">' + fmtDur(tr.d) + '</span>' +
                    '</span>' +
                    '<span class="audio-eq hidden flex-shrink-0" aria-hidden="true"><span></span><span></span><span></span></span>' +
                    '<i data-lucide="play" class="audio-ico-play w-4 h-4 text-saffron-500 flex-shrink-0"></i>' +
                    '<i data-lucide="pause" class="audio-ico-pause w-4 h-4 text-saffron-700 flex-shrink-0 hidden"></i>' +
                '</button>';
            const btn = li.querySelector('.audio-track');
            btn.addEventListener('click', (function (a, b) { return function () { toggleTrack(a, b); }; })(ii, ti));
            itemRows.push({
                root: btn,
                icoPlay: btn.querySelector('.audio-ico-play'),
                icoPause: btn.querySelector('.audio-ico-pause'),
                eq: btn.querySelector('.audio-eq')
            });
            ul.appendChild(li);
        });
        list.appendChild(ul);
        rows[ii] = itemRows;

        // ── Footer link ──
        const footer = document.createElement('a');
        footer.href = 'https://archive.org/details/' + it.id;
        footer.target = '_blank';
        footer.rel = 'noopener noreferrer';
        footer.className = 'mt-auto flex items-center justify-center space-x-1.5 text-saffron-600 hover:text-saffron-700 text-xs font-medium py-3 border-t border-saffron-100';
        footer.innerHTML = '<span>' + esc(listenText) + '</span><i data-lucide="external-link" class="w-3.5 h-3.5"></i>';

        card.appendChild(head);
        card.appendChild(list);
        card.appendChild(footer);
        grid.appendChild(card);

        // ── Events ──
        head.addEventListener('click', function (e) {
            if (e.target.closest('.audio-play-all')) return;
            toggleCard(card, list, head);
        });
        head.addEventListener('keydown', function (e) {
            if (e.key === 'Enter' || e.key === ' ') {
                e.preventDefault();
                toggleCard(card, list, head);
            }
        });
        card.querySelector('.audio-play-all').addEventListener('click', function (e) {
            e.stopPropagation();
            playTrack(ii, 0);
        });
    });

    // ───── Card expand / collapse (one open at a time) ─────
    function setChevrons(head, open) {
        head.querySelectorAll('.audio-chev').forEach(function (c) {
            c.classList.toggle('rotate-180', open);
        });
    }

    function toggleCard(card, list, head) {
        const willOpen = !card.classList.contains('audio-open');

        // Close the previously open card
        if (openCard && openCard.card !== card) {
            openCard.card.classList.remove('audio-open');
            openCard.list.style.maxHeight = '0px';
            openCard.head.setAttribute('aria-expanded', 'false');
            setChevrons(openCard.head, false);
        }

        if (willOpen) {
            card.classList.add('audio-open');
            list.style.maxHeight = Math.min(list.scrollHeight, 520) + 'px';
            head.setAttribute('aria-expanded', 'true');
            setChevrons(head, true);
            openCard = { card: card, list: list, head: head };
        } else {
            card.classList.remove('audio-open');
            list.style.maxHeight = '0px';
            head.setAttribute('aria-expanded', 'false');
            setChevrons(head, false);
            openCard = null;
        }
    }

    // ───── Player controls ─────
    function playTrack(ii, ti) {
        const it = DATA[ii];
        const tr = it.tracks[ti];
        current = { ii: ii, ti: ti };
        audioEl.src = trackUrl(it.id, tr.f);
        barThumb.src = itemImg(it.id);
        barTitle.textContent = tr.t;
        barSub.textContent = it.title;
        bar.classList.remove('hidden');
        const p = audioEl.play();
        if (p && p.catch) p.catch(function () {});
        syncRows();
    }

    function toggleTrack(ii, ti) {
        if (current && current.ii === ii && current.ti === ti) {
            if (audioEl.paused) {
                const p = audioEl.play();
                if (p && p.catch) p.catch(function () {});
            } else {
                audioEl.pause();
            }
            syncRows();
            return;
        }
        playTrack(ii, ti);
    }

    function stopPlayback() {
        audioEl.pause();
        audioEl.removeAttribute('src');
        audioEl.load();
        current = null;
        bar.classList.add('hidden');
        barProg.style.width = '0%';
        barTime.textContent = '0:00 / 0:00';
        syncRows();
    }

    function syncRows() {
        rows.forEach(function (itemRows, ii) {
            itemRows.forEach(function (r, ti) {
                const active = current && current.ii === ii && current.ti === ti;
                const playing = active && !audioEl.paused;
                r.root.classList.toggle('bg-saffron-100', active);
                r.icoPlay.classList.toggle('hidden', active);
                r.icoPause.classList.toggle('hidden', !(active && !playing));
                r.eq.classList.toggle('hidden', !playing);
                r.eq.classList.toggle('paused', active && !playing);
            });
        });
        const playing = !!(current && !audioEl.paused);
        icoPlay.classList.toggle('hidden', playing);
        icoPause.classList.toggle('hidden', !playing);
    }

    function updateProgress() {
        if (!current) return;
        const d = audioEl.duration || 0;
        const t = audioEl.currentTime || 0;
        barTime.textContent = fmtDur(t) + ' / ' + fmtDur(d);
        barProg.style.width = d ? (t / d) * 100 + '%' : '0%';
    }

    // ───── Audio element events ─────
    audioEl.addEventListener('play', syncRows);
    audioEl.addEventListener('pause', syncRows);
    audioEl.addEventListener('timeupdate', updateProgress);
    audioEl.addEventListener('loadedmetadata', updateProgress);
    audioEl.addEventListener('ended', function () {
        if (!current) return;
        const next = current.ti + 1;
        if (next < DATA[current.ii].tracks.length) {
            playTrack(current.ii, next);
        } else {
            stopPlayback();
        }
    });

    // ───── Player bar events ─────
    btnToggle.addEventListener('click', function () {
        if (!current) return;
        if (audioEl.paused) {
            const p = audioEl.play();
            if (p && p.catch) p.catch(function () {});
        } else {
            audioEl.pause();
        }
    });

    btnClose.addEventListener('click', stopPlayback);

    barSeek.addEventListener('click', function (e) {
        if (!current) return;
        const rect = barSeek.getBoundingClientRect();
        const ratio = Math.min(Math.max((e.clientX - rect.left) / rect.width, 0), 1);
        if (audioEl.duration) audioEl.currentTime = ratio * audioEl.duration;
    });

    // ───── Initialize ─────
    if (window.lucide && window.lucide.createIcons) window.lucide.createIcons();
})();