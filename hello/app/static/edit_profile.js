// Edit Profile page JavaScript
document.addEventListener('DOMContentLoaded', function() {
  const profilePic = document.getElementById('profilePic');
  const dropdownMenu = document.getElementById('dropdownMenu');
  const logoutBtn = document.getElementById('logoutBtn');
  const fileInput = document.getElementById('profile_picture');
  const currentProfilePic = document.querySelector('.current-profile-pic');

  // Profile dropdown functionality
  if (profilePic && dropdownMenu) {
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
  }

  // Logout button
  if (logoutBtn) {
    logoutBtn.addEventListener('click', (e) => {
      e.preventDefault();
      window.location.href = '/logout/';
    });
  }

  // Preview uploaded image
  if (fileInput && currentProfilePic) {
    fileInput.addEventListener('change', function(e) {
      const file = e.target.files[0];
      if (file && file.type.startsWith('image/')) {
        const reader = new FileReader();
        reader.onload = function(e) {
          currentProfilePic.src = e.target.result;
        };
        reader.readAsDataURL(file);
      }
    });
  }
});

