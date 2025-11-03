// Base JavaScript for authenticated pages - Profile dropdown functionality
// Function to format date
function formatDate(date) {
  const now = new Date();
  const diff = now - date;
  
  if (diff < 60000) { // less than 1 minute
    return 'Just now';
  } else if (diff < 3600000) { // less than 1 hour
    const minutes = Math.floor(diff / 60000);
    return `${minutes} minute${minutes > 1 ? 's' : ''} ago`;
  } else if (diff < 86400000) { // less than 1 day
    const hours = Math.floor(diff / 3600000);
    return `${hours} hour${hours > 1 ? 's' : ''} ago`;
  } else {
    return date.toLocaleDateString('en-US', {
      year: 'numeric',
      month: 'short',
      day: 'numeric'
    });
  }
}

// Function to create a new comment element
function createCommentElement(comment, userName) {
  const commentDiv = document.createElement('div');
  commentDiv.className = 'wp-comment-item';
  
  commentDiv.innerHTML = `
    <div class="wp-comment-header">
      <span class="wp-comment-author">${userName}</span>
      <span class="wp-comment-time">${formatDate(new Date())}</span>
    </div>
    <div class="wp-comment-content">
      ${comment}
    </div>
  `;
  
  return commentDiv;
}

// Function to toggle comment form visibility
function toggleCommentForm() {
  const commentForm = document.querySelector('.wp-comment-form-container');
  if (commentForm) {
    const isHidden = commentForm.style.display === 'none';
    commentForm.style.display = isHidden ? 'block' : 'none';
    
    // Focus on textarea when showing the form
    if (isHidden) {
      const textarea = commentForm.querySelector('.wp-comment-textarea');
      if (textarea) {
        textarea.focus();
      }
    }
  }
}

// Function to handle comment submission
function handleCommentSubmit(event) {
  event.preventDefault();
  
  const textarea = document.getElementById('commentText');
  const comment = textarea.value.trim();
  
  if (comment) {
    // Get the comments list container
    const commentsList = document.querySelector('.wp-comments-list');
    
    // Create new comment element
    // Note: In a real application, you would get the actual username from the server
    const commentElement = createCommentElement(comment, 'User');
    
    // Add the new comment at the top of the list
    if (commentsList.firstChild) {
      commentsList.insertBefore(commentElement, commentsList.firstChild);
    } else {
      commentsList.appendChild(commentElement);
    }
    
    // Clear the textarea and hide the form
    textarea.value = '';
    toggleCommentForm();
  }
}

document.addEventListener('DOMContentLoaded', function() {
  const profilePic = document.getElementById('profilePic');
  const dropdownMenu = document.getElementById('dropdownMenu');
  const logoutBtn = document.getElementById('logoutBtn');

  if (!profilePic || !dropdownMenu) {
    return; // Exit if elements don't exist
  }

  // Toggle dropdown
  profilePic.addEventListener('click', (e) => {
    e.stopPropagation();
    dropdownMenu.classList.toggle('show');
  });

  // Close dropdown when clicking outside
  document.addEventListener('click', (e) => {
    if (!profilePic.contains(e.target) && !dropdownMenu.contains(e.target)) {
      dropdownMenu.classList.remove('show');
    }
  });

  // Logout button functionality
  if (logoutBtn) {
    logoutBtn.addEventListener('click', (e) => {
      e.preventDefault();
      // Get logout URL from data attribute or construct it
      const logoutUrl = logoutBtn.dataset.logoutUrl || '/logout/';
      window.location.href = logoutUrl;
    });
  }
});

