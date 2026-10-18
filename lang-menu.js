/* ============================================================
   Sayadaw U Kumārābhivaṃsa — Language Switcher & Persistence
   ============================================================ */

(function () {
    'use strict';

    var STORAGE_KEY = 'preferred_lang';

    // Global function to switch language and save choice
    window.switchLanguage = function (lang, url, event) {
        try {
            localStorage.setItem(STORAGE_KEY, lang);
        } catch (e) {
            // LocalStorage might be blocked or private mode
        }
        if (event) {
            // If user clicked with Ctrl/Cmd/Shift or middle click, allow opening in new tab
            if (event.ctrlKey || event.metaKey || event.shiftKey || (event.button && event.button !== 0)) {
                return true;
            }
            if (event.preventDefault) {
                event.preventDefault();
            }
        }
        window.location.href = url;
    };

    // If no preferred language is stored yet, record the current page's language
    // (do NOT overwrite an existing saved preference on direct link visits)
    try {
        var docLang = document.documentElement.lang;
        if (docLang && !localStorage.getItem(STORAGE_KEY)) {
            localStorage.setItem(STORAGE_KEY, docLang);
        }
    } catch (e) {}

    function initLangPicker() {
        var desktopBtn = document.getElementById('lang-btn-desktop');
        var desktopDropdown = document.getElementById('lang-dropdown-desktop');
        var quickBtn = document.getElementById('mobile-lang-quick-btn');
        var mobileMenu = document.getElementById('mobile-menu');

        if (desktopBtn && desktopDropdown) {
            desktopBtn.addEventListener('click', function (e) {
                e.stopPropagation();
                var isHidden = desktopDropdown.classList.contains('hidden');
                if (isHidden) {
                    desktopDropdown.classList.remove('hidden');
                    desktopBtn.setAttribute('aria-expanded', 'true');
                } else {
                    desktopDropdown.classList.add('hidden');
                    desktopBtn.setAttribute('aria-expanded', 'false');
                }
            });

            // Close on click outside
            document.addEventListener('click', function (e) {
                if (!desktopDropdown.classList.contains('hidden') &&
                    !desktopBtn.contains(e.target) &&
                    !desktopDropdown.contains(e.target)) {
                    desktopDropdown.classList.add('hidden');
                    desktopBtn.setAttribute('aria-expanded', 'false');
                }
            });

            // Close on Escape
            document.addEventListener('keydown', function (e) {
                if (e.key === 'Escape' && !desktopDropdown.classList.contains('hidden')) {
                    desktopDropdown.classList.add('hidden');
                    desktopBtn.setAttribute('aria-expanded', 'false');
                }
            });
        }

        // Quick mobile button opens mobile menu and scrolls to language selector
        if (quickBtn && mobileMenu) {
            quickBtn.addEventListener('click', function (e) {
                e.stopPropagation();
                mobileMenu.classList.remove('hidden');
                var mobileLangSec = document.getElementById('mobile-lang-section');
                if (mobileLangSec) {
                    mobileLangSec.scrollIntoView({ behavior: 'smooth' });
                }
            });
        }
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', initLangPicker);
    } else {
        initLangPicker();
    }
})();
