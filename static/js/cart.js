/**
 * ============================================================================
 * BiteBox Food Delivery - Shopping Cart JavaScript Engine
 * Demonstrating Vanilla JS concepts from WAD 2 Syllabus:
 * - Asynchronous Fetch API (AJAX with Django backend)
 * - CSRF Token Handling for secure POST requests
 * - Dynamic DOM manipulation & Badge updates
 * - Event Delegation & Listeners
 * - Number formatting and conditional calculations
 * ============================================================================
 */

document.addEventListener('DOMContentLoaded', function () {
  'use strict';

  // Helper: Retrieve CSRF Token from meta tag
  const getCsrfToken = () => {
    const metaTag = document.querySelector('meta[name="csrf-token"]');
    return metaTag ? metaTag.getAttribute('content') : '';
  };

  // Helper: Show floating toast notification dynamically
  const showToast = (message, type = 'success') => {
    let container = document.getElementById('toastContainer');
    if (!container) {
      container = document.createElement('div');
      container.id = 'toastContainer';
      container.className = 'toast-container';
      document.body.appendChild(container);
    }

    const toast = document.createElement('div');
    toast.className = `toast-alert toast-${type}`;
    toast.innerHTML = `
      <div class="toast-icon">
        <svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.5">
          <polyline points="20 6 9 17 4 12"/>
        </svg>
      </div>
      <div class="toast-content">${message}</div>
      <button type="button" class="toast-close" onclick="this.parentElement.remove()">&times;</button>
    `;
    container.appendChild(toast);

    setTimeout(() => {
      toast.style.transition = 'opacity 0.4s ease, transform 0.4s ease';
      toast.style.opacity = '0';
      toast.style.transform = 'translateX(50px)';
      setTimeout(() => toast.remove(), 400);
    }, 3500);
  };

  // Helper: Update all Cart Count Badges and Bars across page
  const updateGlobalCartUI = (totalItems, subtotal) => {
    // 1. Navbar badge
    const navBadge = document.getElementById('navCartBadge');
    if (navBadge) {
      navBadge.textContent = totalItems;
      // Pulse animation
      navBadge.style.transform = 'scale(1.35)';
      setTimeout(() => navBadge.style.transform = 'scale(1)', 250);
    }

    // 2. Floating bottom cart bar on restaurant details page
    const floatingBar = document.getElementById('floatingCartBar');
    const floatingCount = document.getElementById('floatingCartItemCount');
    const floatingSubtotal = document.getElementById('floatingCartSubtotal');

    if (floatingBar && floatingCount && floatingSubtotal) {
      if (totalItems > 0) {
        floatingCount.textContent = totalItems;
        floatingSubtotal.textContent = Math.round(subtotal);
        floatingBar.classList.add('active');
      } else {
        floatingBar.classList.remove('active');
      }
    }
  };

  // --------------------------------------------------------------------------
  // 1. Asynchronous "ADD TO CART" (Home & Restaurant Detail Pages)
  // --------------------------------------------------------------------------
  const addCartButtons = document.querySelectorAll('.js-add-cart-btn');

  addCartButtons.forEach(button => {
    button.addEventListener('click', function (e) {
      e.preventDefault();

      const addUrl = this.getAttribute('data-add-url');
      const itemName = this.getAttribute('data-item-name') || 'Item';
      const csrfToken = getCsrfToken();

      // UI Loading state
      const originalHtml = this.innerHTML;
      this.innerHTML = '<span class="btn-text">ADDING...</span>';
      this.disabled = true;

      fetch(addUrl, {
        method: 'POST',
        headers: {
          'X-Requested-With': 'XMLHttpRequest',
          'X-CSRFToken': csrfToken,
          'Content-Type': 'application/x-www-form-urlencoded',
        },
        body: 'quantity=1'
      })
      .then(response => {
        if (!response.ok) {
          throw new Error('Network response was not ok');
        }
        return response.json();
      })
      .then(data => {
        if (data.success) {
          // Update global counts
          updateGlobalCartUI(data.cart_total_items, data.cart_subtotal);

          // Feedback toast
          showToast(`Added <strong>${itemName}</strong> to your cart!`, 'success');

          // Temporary success button state
          this.innerHTML = '<span class="btn-text">ADDED ✓</span>';
          this.style.backgroundColor = 'var(--primary)';
          this.style.color = '#fff';

          setTimeout(() => {
            this.innerHTML = originalHtml;
            this.style.backgroundColor = '';
            this.style.color = '';
            this.disabled = false;
          }, 1200);
        }
      })
      .catch(error => {
        console.error('Add to cart failed:', error);
        // Fallback: standard navigation if JS fetch fails
        window.location.href = addUrl;
      });
    });
  });

  // --------------------------------------------------------------------------
  // 2. Shopping Cart Page: Quantity Adjustments (+ and -) via AJAX
  // --------------------------------------------------------------------------
  const setupCartPageControls = () => {
    // Quantity Increment
    const incButtons = document.querySelectorAll('.js-cart-inc-btn');
    incButtons.forEach(btn => {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        const url = this.getAttribute('data-url');
        const itemId = this.getAttribute('data-item-id');
        modifyCartItem(url, itemId, 'inc');
      });
    });

    // Quantity Decrement
    const decButtons = document.querySelectorAll('.js-cart-dec-btn');
    decButtons.forEach(btn => {
      btn.addEventListener('click', function (e) {
        e.preventDefault();
        const url = this.getAttribute('data-url');
        const itemId = this.getAttribute('data-item-id');
        modifyCartItem(url, itemId, 'dec');
      });
    });
  };

  const modifyCartItem = (url, itemId, operation) => {
    const csrfToken = getCsrfToken();

    fetch(url, {
      method: 'POST',
      headers: {
        'X-Requested-With': 'XMLHttpRequest',
        'X-CSRFToken': csrfToken,
        'Content-Type': 'application/x-www-form-urlencoded',
      }
    })
    .then(res => res.json())
    .then(data => {
      if (data.success) {
        // If whole cart became empty or item removed completely, reload page to refresh state cleanly
        if (data.cart_total_items === 0 || data.item_quantity === 0) {
          window.location.reload();
          return;
        }

        // Update item quantity on cart row
        const qtyElement = document.getElementById(`qty-${itemId}`);
        if (qtyElement) {
          qtyElement.textContent = data.item_quantity;
        }

        // Update Bill Summary totals
        const subtotalEl = document.getElementById('summarySubtotal');
        const deliveryEl = document.getElementById('summaryDelivery');
        const taxEl = document.getElementById('summaryTax');
        const totalEl = document.getElementById('summaryTotal');

        if (subtotalEl) subtotalEl.textContent = `₹${data.cart_subtotal.toFixed(2)}`;
        if (deliveryEl) {
          deliveryEl.textContent = data.delivery_fee === 0 ? 'FREE' : `₹${data.delivery_fee.toFixed(2)}`;
          deliveryEl.className = data.delivery_fee === 0 ? 'bill-val text-success' : 'bill-val';
        }
        if (taxEl) taxEl.textContent = `₹${data.tax.toFixed(2)}`;
        if (totalEl) totalEl.textContent = `₹${data.cart_total.toFixed(2)}`;

        // Update global navbar badge
        updateGlobalCartUI(data.cart_total_items, data.cart_subtotal);
      }
    })
    .catch(err => {
      console.error('Cart update failed:', err);
      window.location.href = url;
    });
  };

  // Run Cart page controls
  setupCartPageControls();
});
