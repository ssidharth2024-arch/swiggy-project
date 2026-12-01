/**
 * ============================================================================
 * BiteBox Food Delivery - Main Client-Side JavaScript
 * Demonstrating Vanilla JS concepts from WAD 2 Syllabus:
 * - DOM Selection & Manipulation
 * - Event Handling & Listeners
 * - Conditional Statements & Ternary Operators
 * - Array Methods (forEach, filter, map)
 * - Object literals & String Methods
 * ============================================================================
 */

document.addEventListener('DOMContentLoaded', function () {
  'use strict';

  // --------------------------------------------------------------------------
  // 1. Mobile Menu Drawer (Event Listeners & DOM Manipulation)
  // --------------------------------------------------------------------------
  const mobileToggle = document.getElementById('mobileMenuToggle');
  const mobileDrawer = document.getElementById('mobileDrawer');
  const drawerClose = document.getElementById('drawerClose');
  const drawerBackdrop = document.getElementById('drawerBackdrop');

  const toggleMobileDrawer = (isOpen) => {
    // Ternary operator demonstration
    const action = isOpen ? 'add' : 'remove';
    mobileDrawer && mobileDrawer.classList[action]('open');
    drawerBackdrop && drawerBackdrop.classList[action]('show');
    document.body.style.overflow = isOpen ? 'hidden' : '';
  };

  if (mobileToggle) {
    mobileToggle.addEventListener('click', () => toggleMobileDrawer(true));
  }
  if (drawerClose) {
    drawerClose.addEventListener('click', () => toggleMobileDrawer(false));
  }
  if (drawerBackdrop) {
    drawerBackdrop.addEventListener('click', () => toggleMobileDrawer(false));
  }

  // --------------------------------------------------------------------------
  // 2. User Account Dropdown Toggle
  // --------------------------------------------------------------------------
  const userMenuToggle = document.getElementById('userMenuToggle');
  const userDropdownPanel = document.getElementById('userDropdownPanel');

  if (userMenuToggle && userDropdownPanel) {
    userMenuToggle.addEventListener('click', function (event) {
      event.stopPropagation();
      userDropdownPanel.classList.toggle('show');
      const isExpanded = userDropdownPanel.classList.contains('show');
      userMenuToggle.setAttribute('aria-expanded', isExpanded ? 'true' : 'false');
    });

    // Close dropdown when clicking outside
    document.addEventListener('click', function (event) {
      if (!userDropdownPanel.contains(event.target)) {
        userDropdownPanel.classList.remove('show');
        userMenuToggle.setAttribute('aria-expanded', 'false');
      }
    });
  }

  // --------------------------------------------------------------------------
  // 3. Auto-Dismiss Flash Toast Notifications
  // --------------------------------------------------------------------------
  const toastAlerts = document.querySelectorAll('.toast-alert');
  // Array Method: forEach
  toastAlerts.forEach((toast, index) => {
    // Set auto-dismiss timer staggered
    setTimeout(() => {
      toast.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
      toast.style.opacity = '0';
      toast.style.transform = 'translateX(50px)';
      setTimeout(() => toast.remove(), 400);
    }, 4500 + (index * 500));
  });

  // --------------------------------------------------------------------------
  // 4. Restaurant Detail Page: In-Menu Live Search & Filters
  // Demonstrating: Array methods filter(), forEach(), String methods toLowerCase(), includes()
  // --------------------------------------------------------------------------
  const menuSearchInput = document.getElementById('menuSearchInput');
  const vegOnlyToggle = document.getElementById('vegOnlyFilterToggle');
  const menuFoodCards = Array.from(document.querySelectorAll('.js-menu-item'));

  if (menuFoodCards.length > 0) {
    // State object
    const filterState = {
      searchQuery: '',
      vegOnly: false
    };

    const applyMenuFilters = () => {
      const q = filterState.searchQuery.toLowerCase().trim();
      const vegFilter = filterState.vegOnly;

      // Array Method: filter() to find matching cards
      const matchingCards = menuFoodCards.filter(card => {
        const itemName = (card.getAttribute('data-name') || '').toLowerCase();
        const isVeg = card.getAttribute('data-veg') === 'true';

        // Conditional checks
        const matchesQuery = q === '' || itemName.includes(q);
        const matchesVeg = !vegFilter || isVeg;

        return matchesQuery && matchesVeg;
      });

      // Array Method: forEach() to toggle visibility
      menuFoodCards.forEach(card => {
        const isVisible = matchingCards.includes(card);
        // Ternary operator for display style
        card.style.display = isVisible ? 'flex' : 'none';
      });

      // Check each category block: hide category header if all items inside are hidden
      const categoryBlocks = document.querySelectorAll('.menu-category-block');
      categoryBlocks.forEach(block => {
        const visibleChildren = block.querySelectorAll('.js-menu-item[style*="display: flex"], .js-menu-item:not([style*="display: none"])');
        block.style.display = visibleChildren.length > 0 ? 'block' : 'none';
      });
    };

    if (menuSearchInput) {
      menuSearchInput.addEventListener('input', function (e) {
        filterState.searchQuery = e.target.value;
        applyMenuFilters();
      });
    }

    if (vegOnlyToggle) {
      vegOnlyToggle.addEventListener('change', function (e) {
        filterState.vegOnly = e.target.checked;
        applyMenuFilters();
      });
    }
  }

  // --------------------------------------------------------------------------
  // 5. Category Sticky Sidebar: Smooth Scroll & Active Indicator
  // --------------------------------------------------------------------------
  const catNavLinks = document.querySelectorAll('.cat-nav-link');
  if (catNavLinks.length > 0) {
    catNavLinks.forEach(link => {
      link.addEventListener('click', function (e) {
        e.preventDefault();
        const targetId = this.getAttribute('href');
        const targetElem = document.querySelector(targetId);
        if (targetElem) {
          catNavLinks.forEach(l => l.classList.remove('active'));
          this.classList.add('active');
          targetElem.scrollIntoView({ behavior: 'smooth', block: 'start' });
        }
      });
    });
  }
});
