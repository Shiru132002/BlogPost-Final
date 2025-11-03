// Home page JavaScript - Login modal functionality
document.addEventListener('DOMContentLoaded', function() {
  const loginModal = document.getElementById('loginModal');
  const closeModalBtn = document.getElementById('closeModalBtn');
  
  // Show login modal function
  window.showLoginPrompt = function() {
    if (loginModal) {
      loginModal.style.display = 'flex';
    }
  };

  // Close login modal function
  window.closeLoginPrompt = function() {
    if (loginModal) {
      loginModal.style.display = 'none';
    }
  };

  // Close modal button
  if (closeModalBtn) {
    closeModalBtn.addEventListener('click', window.closeLoginPrompt);
  }

  // Close modal when clicking outside of it
  if (loginModal) {
    loginModal.addEventListener('click', function(event) {
      if (event.target === loginModal) {
        loginModal.style.display = 'none';
      }
    });
  }

  // Add click handlers to post cards
  const postCards = document.querySelectorAll('.wp-post-card');
  postCards.forEach(card => {
    card.addEventListener('click', function(e) {
      // Don't trigger if clicking on a link inside the card
      if (e.target.tagName === 'A' || e.target.closest('a')) {
        return;
      }
      
      const postUrl = card.dataset.postUrl;
      const requiresAuth = card.dataset.requiresAuth === 'true';
      
      if (postUrl) {
        if (requiresAuth) {
          // Show login modal for unauthenticated users
          window.showLoginPrompt();
        } else {
          // Navigate to post
          window.location.href = postUrl;
        }
      }
    });
  });
});

