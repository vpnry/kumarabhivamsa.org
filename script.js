/* ============================================================
   Sayadaw U Kumārābhivaṃsa — Interactive Scripts
   Smooth scrolling, navigation, scroll animations, particles
   ============================================================ */

(function () {
    'use strict';

    // ───── DOM References ─────
    const nav = document.getElementById('main-nav');
    const navToggle = document.getElementById('nav-toggle');
    const navMenu = document.getElementById('nav-menu');
    const navLinks = document.querySelectorAll('.nav-link');
    const backToTop = document.getElementById('back-to-top');
    const heroParticles = document.querySelector('.hero-particles');
    const sections = document.querySelectorAll('.section, .quote-section');

    // ───── Utility: Throttle ─────
    function throttle(fn, wait) {
        let last = 0;
        return function (...args) {
            const now = Date.now();
            if (now - last >= wait) {
                last = now;
                fn.apply(this, args);
            }
        };
    }

    // ───── Navigation: Scroll state ─────
    function updateNavScroll() {
        const scrolled = window.scrollY > 60;
        nav.classList.toggle('scrolled', scrolled);

        // Back to top button
        if (backToTop) {
            backToTop.classList.toggle('visible', window.scrollY > 600);
        }
    }

    window.addEventListener('scroll', throttle(updateNavScroll, 50), { passive: true });
    updateNavScroll(); // Initial check

    // ───── Navigation: Mobile Toggle ─────
    if (navToggle && navMenu) {
        navToggle.addEventListener('click', function () {
            const isOpen = navMenu.classList.toggle('open');
            navToggle.classList.toggle('active', isOpen);
            navToggle.setAttribute('aria-expanded', isOpen);
            document.body.style.overflow = isOpen ? 'hidden' : '';
        });

        // Close menu when a nav link is clicked
        navLinks.forEach(function (link) {
            link.addEventListener('click', function () {
                navMenu.classList.remove('open');
                navToggle.classList.remove('active');
                navToggle.setAttribute('aria-expanded', 'false');
                document.body.style.overflow = '';
            });
        });

        // Close menu on Escape
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape' && navMenu.classList.contains('open')) {
                navMenu.classList.remove('open');
                navToggle.classList.remove('active');
                navToggle.setAttribute('aria-expanded', 'false');
                document.body.style.overflow = '';
            }
        });
    }

    // ───── Navigation: Active section highlighting ─────
    function updateActiveSection() {
        const scrollPos = window.scrollY + window.innerHeight * 0.35;
        let currentSection = '';

        sections.forEach(function (section) {
            if (section.id && section.offsetTop <= scrollPos) {
                currentSection = section.id;
            }
        });

        navLinks.forEach(function (link) {
            const sectionId = link.getAttribute('data-section');
            link.classList.toggle('active', sectionId === currentSection);
        });
    }

    window.addEventListener('scroll', throttle(updateActiveSection, 100), { passive: true });

    // ───── Scroll Reveal Animations ─────
    function initScrollReveal() {
        const revealElements = document.querySelectorAll('.reveal-up, .reveal-left, .reveal-right');

        // Check for reduced motion preference
        if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
            revealElements.forEach(function (el) {
                el.classList.add('revealed');
            });
            return;
        }

        const observer = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        // Stagger children if in a group
                        const delay = entry.target.dataset.delay || 0;
                        setTimeout(function () {
                            entry.target.classList.add('revealed');
                        }, parseInt(delay));
                        observer.unobserve(entry.target);
                    }
                });
            },
            {
                threshold: 0.1,
                rootMargin: '0px 0px -60px 0px',
            }
        );

        revealElements.forEach(function (el, index) {
            // Auto-assign stagger delay to adjacent siblings
            const parent = el.parentElement;
            if (parent) {
                const siblings = Array.from(parent.children).filter(function (child) {
                    return child.classList.contains('reveal-up') ||
                           child.classList.contains('reveal-left') ||
                           child.classList.contains('reveal-right');
                });
                const siblingIndex = siblings.indexOf(el);
                if (siblingIndex > 0 && !el.dataset.delay) {
                    el.dataset.delay = siblingIndex * 100;
                }
            }
            observer.observe(el);
        });
    }

    // ───── Hero: Floating Particles ─────
    function createParticles() {
        if (!heroParticles) return;
        if (window.matchMedia('(prefers-reduced-motion: reduce)').matches) return;

        var particleCount = window.innerWidth < 680 ? 12 : 25;

        for (var i = 0; i < particleCount; i++) {
            var particle = document.createElement('div');
            particle.className = 'hero-particle';
            particle.style.left = Math.random() * 100 + '%';
            particle.style.animationDuration = (15 + Math.random() * 25) + 's';
            particle.style.animationDelay = (Math.random() * 20) + 's';
            particle.style.width = (2 + Math.random() * 3) + 'px';
            particle.style.height = particle.style.width;
            particle.style.opacity = (0.15 + Math.random() * 0.35).toString();
            heroParticles.appendChild(particle);
        }
    }

    // ───── Smooth scroll for anchor links ─────
    document.querySelectorAll('a[href^="#"]').forEach(function (anchor) {
        anchor.addEventListener('click', function (e) {
            var targetId = this.getAttribute('href');
            if (targetId === '#') return;

            var target = document.querySelector(targetId);
            if (target) {
                e.preventDefault();
                var navHeight = parseInt(getComputedStyle(document.documentElement).getPropertyValue('--nav-h')) || 72;
                var targetTop = target.getBoundingClientRect().top + window.scrollY - navHeight;

                window.scrollTo({
                    top: targetTop,
                    behavior: 'smooth'
                });

                // Update URL without scrolling
                history.pushState(null, null, targetId);
            }
        });
    });

    // ───── Lazy loading enhancement for YouTube iframes ─────
    function initLazyIframes() {
        var iframes = document.querySelectorAll('.video-wrapper iframe');

        var observer = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        var iframe = entry.target;
                        var src = iframe.getAttribute('src');
                        if (src && !iframe.dataset.loaded) {
                            // Force reload to start loading
                            iframe.setAttribute('src', src);
                            iframe.dataset.loaded = 'true';
                        }
                        observer.unobserve(iframe);
                    }
                });
            },
            {
                rootMargin: '200px',
            }
        );

        iframes.forEach(function (iframe) {
            // Store src and clear it for lazy loading
            var src = iframe.getAttribute('src');
            if (src) {
                iframe.dataset.src = src;
                iframe.removeAttribute('src');
                observer.observe(iframe);
            }
        });

        // Restore src when observed
        var lazyObserver = new IntersectionObserver(
            function (entries) {
                entries.forEach(function (entry) {
                    if (entry.isIntersecting) {
                        var iframe = entry.target;
                        if (iframe.dataset.src) {
                            iframe.setAttribute('src', iframe.dataset.src);
                            delete iframe.dataset.src;
                        }
                        lazyObserver.unobserve(iframe);
                    }
                });
            },
            { rootMargin: '300px' }
        );

        iframes.forEach(function (iframe) {
            if (iframe.dataset.src) {
                lazyObserver.observe(iframe);
            }
        });
    }

    // ───── Initialize everything on DOM ready ─────
    function init() {
        createParticles();
        initScrollReveal();
        initLazyIframes();
        updateActiveSection();
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', init);
    } else {
        init();
    }

})();
