const API_ENDPOINTS = {
    profile: 'http://localhost:8001/api/profile',
    projects: 'http://localhost:8002/api/projects',
    contact: 'http://localhost:8003/api/contact'
};

document.addEventListener('DOMContentLoaded', () => {
    initNavigation();
    initThemeToggle();
    initScrollEffects();
    initApiContent();
    initContactForm();
    initRevealAnimations();
    updateFooterYear();
});

function initApiContent() {
    const failures = [];
    const load = async (name, url, update) => {
        try {
            update(await requestJson(url));
        } catch (error) {
            console.error(`${name} API could not be loaded.`, error);
            failures.push(name);
        }
    };

    Promise.all([
        load('Profile', API_ENDPOINTS.profile, updateProfile),
        load('Projects', API_ENDPOINTS.projects, updateProjects)
    ]).then(() => {
        if (failures.length) {
            showNotification(`Live ${failures.join(' and ').toLowerCase()} data is unavailable. Showing the saved portfolio content.`, 'info');
        }
    });
}

async function requestJson(url, options) {
    const response = await fetch(url, options);
    const data = await response.json();
    if (!response.ok) {
        throw new Error(data.detail || `Request failed with status ${response.status}.`);
    }
    return data;
}

function updateProfile(profile) {
    document.querySelectorAll('[data-profile-field="name"]').forEach(element => {
        element.textContent = profile.name;
    });
    document.querySelectorAll('[data-profile-field="role"]').forEach(element => {
        const roleParts = profile.role.split(' & ');
        if (roleParts.length === 2) {
            const separator = document.createElement('span');
            separator.textContent = '&';
            element.replaceChildren(
                document.createTextNode(`${roleParts[0]} `),
                separator,
                document.createTextNode(` ${roleParts[1]}`)
            );
        } else {
            element.textContent = profile.role;
        }
    });
    document.querySelectorAll('[data-profile-field="summary"]').forEach(element => {
        element.textContent = profile.summary;
    });
    document.querySelectorAll('[data-profile-field="location"]').forEach(element => {
        element.textContent = profile.location;
    });
}

function updateProjects(projects) {
    projects.forEach(project => {
        const card = Array.from(document.querySelectorAll('.project-card'))
            .find(element => element.dataset.projectSlug === project.slug);
        if (!card) return;

        const content = card.querySelector('.project-content');
        if (!content) return;
        const title = content.querySelector('h3');
        const description = content.querySelector('p');
        const category = content.querySelector('.project-meta span:first-child');
        const technologies = content.querySelector('.project-tech');
        if (title) title.textContent = project.title;
        if (description) description.textContent = project.description;
        if (category) category.textContent = project.category;
        if (technologies) {
            technologies.replaceChildren(...project.technologies.map(technology => {
                const tag = document.createElement('span');
                tag.textContent = technology;
                return tag;
            }));
        }

        const link = content.querySelector('.project-link');
        if (link) {
            if (project.repository_url) link.href = project.repository_url;
            else link.remove();
        }
    });
}

function initNavigation() {
    const navbar = document.getElementById('navbar');
    const hamburger = document.getElementById('hamburger');
    const navMenu = document.getElementById('nav-menu');
    const navLinks = Array.from(document.querySelectorAll('.nav-link'));
    const sections = navLinks
        .map(link => document.querySelector(link.getAttribute('href')))
        .filter(Boolean);

    const closeMenu = () => {
        if (!hamburger || !navMenu) return;
        hamburger.classList.remove('active');
        navMenu.classList.remove('active');
        hamburger.setAttribute('aria-expanded', 'false');
        hamburger.setAttribute('aria-label', 'Open navigation');
    };

    if (hamburger && navMenu) {
        hamburger.addEventListener('click', () => {
            const isOpen = hamburger.classList.toggle('active');
            navMenu.classList.toggle('active', isOpen);
            hamburger.setAttribute('aria-expanded', String(isOpen));
            hamburger.setAttribute('aria-label', isOpen ? 'Close navigation' : 'Open navigation');
        });
    }

    navLinks.forEach(link => {
        link.addEventListener('click', event => {
            const target = document.querySelector(link.getAttribute('href'));
            if (!target) return;
            event.preventDefault();
            target.scrollIntoView({ behavior: 'smooth', block: 'start' });
            closeMenu();
        });
    });

    let ticking = false;
    const updateNavigation = () => {
        navbar?.classList.toggle('is-scrolled', window.scrollY > 18);
        const current = sections.find(section => {
            const bounds = section.getBoundingClientRect();
            return bounds.top <= 135 && bounds.bottom > 135;
        });
        navLinks.forEach(link => {
            const active = current && link.getAttribute('href') === `#${current.id}`;
            link.classList.toggle('active', Boolean(active));
            if (active) link.setAttribute('aria-current', 'location');
            else link.removeAttribute('aria-current');
        });
        ticking = false;
    };
    window.addEventListener('scroll', () => {
        if (ticking) return;
        ticking = true;
        window.requestAnimationFrame(updateNavigation);
    }, { passive: true });
    updateNavigation();

    document.addEventListener('keydown', event => {
        if (event.key === 'Escape') closeMenu();
    });
}

function initThemeToggle() {
    const toggle = document.getElementById('theme-toggle');
    if (!toggle) return;

    const icon = toggle.querySelector('i');
    const systemTheme = window.matchMedia('(prefers-color-scheme: dark)');
    const getSavedTheme = () => {
        try {
            return window.localStorage.getItem('theme');
        } catch {
            return null;
        }
    };
    const applyTheme = theme => {
        document.documentElement.setAttribute('data-color-scheme', theme);
        document.documentElement.style.colorScheme = theme;
        if (icon) icon.className = theme === 'dark' ? 'fas fa-sun' : 'fas fa-moon';
        toggle.setAttribute('aria-label', theme === 'dark' ? 'Switch to light theme' : 'Switch to dark theme');
    };
    const storedTheme = getSavedTheme();
    applyTheme(storedTheme || (systemTheme.matches ? 'dark' : 'light'));

    toggle.addEventListener('click', () => {
        const nextTheme = document.documentElement.getAttribute('data-color-scheme') === 'dark' ? 'light' : 'dark';
        applyTheme(nextTheme);
        try {
            window.localStorage.setItem('theme', nextTheme);
        } catch {
            showNotification('Theme changed for this visit. Browser storage is unavailable.', 'info');
        }
    });

    systemTheme.addEventListener('change', event => {
        if (!getSavedTheme()) applyTheme(event.matches ? 'dark' : 'light');
    });
}

function initScrollEffects() {
    const scrollToTop = document.getElementById('scroll-to-top');
    if (!scrollToTop) return;

    let ticking = false;
    const updateButton = () => {
        scrollToTop.classList.toggle('visible', window.scrollY > 450);
        ticking = false;
    };
    window.addEventListener('scroll', () => {
        if (ticking) return;
        ticking = true;
        window.requestAnimationFrame(updateButton);
    }, { passive: true });
    updateButton();
    scrollToTop.addEventListener('click', () => window.scrollTo({ top: 0, behavior: 'smooth' }));
}

function initContactForm() {
    const form = document.getElementById('contact-form');
    if (!form) return;

    form.addEventListener('submit', async event => {
        event.preventDefault();
        if (!form.reportValidity()) return;
        const formData = new FormData(form);
        const name = String(formData.get('name') || '').trim();
        const email = String(formData.get('email') || '').trim();
        const subject = String(formData.get('subject') || '').trim();
        const message = String(formData.get('message') || '').trim();
        if (!name || !email || !subject || !message) {
            showNotification('Please complete each field before preparing your email.', 'error');
            return;
        }

        const body = `Name: ${name}\nEmail: ${email}\n\nMessage:\n${message}`;
        const mailto = `mailto:aniketbgs07@gmail.com?subject=${encodeURIComponent(subject)}&body=${encodeURIComponent(body)}`;
        try {
            await requestJson(API_ENDPOINTS.contact, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ name, email, subject, message })
            });
            showNotification('Your message was saved. Your email app should open with a copy ready to send.', 'success');
        } catch (error) {
            console.error('Contact API could not save the message.', error);
            showNotification('The website could not save your message. Your email app will still open so you can send it directly.', 'error');
        }
        window.location.href = mailto;
    });
}

function initRevealAnimations() {
    const elements = document.querySelectorAll('.reveal');
    if (!('IntersectionObserver' in window)) {
        elements.forEach(element => element.classList.add('is-visible'));
        return;
    }

    const observer = new IntersectionObserver(entries => {
        entries.forEach(entry => {
            if (!entry.isIntersecting) return;
            entry.target.classList.add('is-visible');
            observer.unobserve(entry.target);
        });
    }, { threshold: 0.12, rootMargin: '0px 0px -35px 0px' });
    elements.forEach(element => observer.observe(element));
}

function updateFooterYear() {
    const year = document.getElementById('current-year');
    if (year) year.textContent = String(new Date().getFullYear());
}

function showNotification(message, type = 'info') {
    document.querySelectorAll('.notification').forEach(notification => notification.remove());
    const notification = document.createElement('div');
    notification.className = `notification notification--${type}`;
    notification.setAttribute('role', 'status');

    const text = document.createElement('span');
    text.textContent = message;
    const close = document.createElement('button');
    close.type = 'button';
    close.className = 'notification-close';
    close.setAttribute('aria-label', 'Dismiss notification');
    close.textContent = '×';
    notification.append(text, close);
    document.body.appendChild(notification);

    window.requestAnimationFrame(() => notification.classList.add('visible'));
    const remove = () => {
        notification.classList.remove('visible');
        window.setTimeout(() => notification.remove(), 260);
    };
    const timeout = window.setTimeout(remove, 5000);
    close.addEventListener('click', () => {
        window.clearTimeout(timeout);
        remove();
    });
}
