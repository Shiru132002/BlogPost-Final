// Wait for DOM to be fully loaded
document.addEventListener('DOMContentLoaded', function() {
  // Image upload handling
  const selectImageBtn = document.getElementById('selectImageBtn');
  const imageInput = document.getElementById('imageInput');
  const useUrlBtn = document.getElementById('useUrlBtn');
  const imageUrlInput = document.getElementById('imageUrlInput');
  const uploadArea = document.querySelector('.upload-area');
  
  if (selectImageBtn && imageInput) {
    selectImageBtn.addEventListener('click', () => {
      imageInput.click();
    });
  }
  
  if (useUrlBtn && imageUrlInput) {
    useUrlBtn.addEventListener('click', () => {
      if (imageUrlInput.classList.contains('hidden-input')) {
        imageUrlInput.classList.remove('hidden-input');
        imageUrlInput.classList.add('url-input');
        useUrlBtn.textContent = 'Upload Image instead';
      } else {
        imageUrlInput.classList.add('hidden-input');
        imageUrlInput.classList.remove('url-input');
        useUrlBtn.textContent = 'Use URL instead';
      }
    });
  }
  
  if (imageInput && uploadArea) {
    imageInput.addEventListener('change', (e) => {
      if (e.target.files.length > 0) {
        const file = e.target.files[0];
        const reader = new FileReader();
        reader.onload = (e) => {
          uploadArea.innerHTML = `<img src="${e.target.result}" alt="Preview" style="max-width: 100%; max-height: 300px; border-radius: 8px; margin-bottom: 10px;" /><p>Cover Image Selected</p><button type="button" id="changeImageBtn">Change Image</button>`;
          const changeImageBtn = document.getElementById('changeImageBtn');
          if (changeImageBtn) {
            changeImageBtn.addEventListener('click', () => {
              location.reload();
            });
          }
        };
        reader.readAsDataURL(file);
      }
    });
  }
  
  // Drag and drop
  if (uploadArea && imageInput) {
    uploadArea.addEventListener('dragover', (e) => {
      e.preventDefault();
      uploadArea.style.borderColor = '#6366f1';
      uploadArea.style.background = '#f0f0ff';
    });
    
    uploadArea.addEventListener('dragleave', () => {
      uploadArea.style.borderColor = '#ccc';
      uploadArea.style.background = '';
    });
    
    uploadArea.addEventListener('drop', (e) => {
      e.preventDefault();
      uploadArea.style.borderColor = '#ccc';
      uploadArea.style.background = '';
      const files = e.dataTransfer.files;
      if (files.length > 0 && files[0].type.startsWith('image/')) {
        // Set the files directly if possible, otherwise create a new change event
        if (imageInput.files && typeof DataTransfer !== 'undefined') {
          try {
            const dataTransfer = new DataTransfer();
            dataTransfer.items.add(files[0]);
            imageInput.files = dataTransfer.files;
            imageInput.dispatchEvent(new Event('change', { bubbles: true }));
          } catch (error) {
            // Fallback for browsers that don't support DataTransfer
            const changeEvent = new Event('change', { bubbles: true });
            Object.defineProperty(changeEvent, 'target', {
              writable: false,
              value: imageInput
            });
            // Manually trigger file input change
            const file = files[0];
            const reader = new FileReader();
            reader.onload = (event) => {
              uploadArea.innerHTML = `<img src="${event.target.result}" alt="Preview" style="max-width: 100%; max-height: 300px; border-radius: 8px; margin-bottom: 10px;" /><p>Cover Image Selected</p><button type="button" id="changeImageBtn">Change Image</button>`;
              const changeImageBtn = document.getElementById('changeImageBtn');
              if (changeImageBtn) {
                changeImageBtn.addEventListener('click', () => {
                  location.reload();
                });
              }
            };
            reader.readAsDataURL(file);
          }
        }
      }
    });
  }

  // Text formatting functionality
  const contentEditor = document.getElementById('contentEditor');
  const contentTextarea = document.getElementById('contentTextarea');
  const boldBtn = document.getElementById('boldBtn');
  const italicBtn = document.getElementById('italicBtn');
  const underlineBtn = document.getElementById('underlineBtn');
  const textSizeBtn = document.getElementById('textSizeBtn');
  const alignBtn = document.getElementById('alignBtn');

  if (!contentEditor || !contentTextarea) {
    return; // Exit if content editor elements don't exist
  }

  // Formatting functions
  function formatText(command, value = null) {
    document.execCommand(command, false, value);
    contentEditor.focus();
  }

  // Bold button
  if (boldBtn) {
    boldBtn.addEventListener('click', () => {
      formatText('bold');
      updateToolbarButtons();
    });
  }

  // Italic button
  if (italicBtn) {
    italicBtn.addEventListener('click', () => {
      formatText('italic');
      updateToolbarButtons();
    });
  }

  // Underline button
  if (underlineBtn) {
    underlineBtn.addEventListener('click', () => {
      formatText('underline');
      updateToolbarButtons();
    });
  }

  // Text size button (toggle between normal and large)
  let fontSizeToggle = false;
  if (textSizeBtn) {
    textSizeBtn.addEventListener('click', () => {
      if (fontSizeToggle) {
        formatText('fontSize', '3');
        fontSizeToggle = false;
      } else {
        formatText('fontSize', '5');
        fontSizeToggle = true;
      }
      updateToolbarButtons();
    });
  }

  // Alignment button (cycle through left, center, right)
  let alignmentIndex = 0;
  const alignments = ['justifyLeft', 'justifyCenter', 'justifyRight'];
  if (alignBtn) {
    alignBtn.addEventListener('click', () => {
      formatText(alignments[alignmentIndex]);
      alignmentIndex = (alignmentIndex + 1) % alignments.length;
      updateToolbarButtons();
    });
  }

  // Update toolbar button states
  function updateToolbarButtons() {
    if (!boldBtn || !italicBtn || !underlineBtn) {
      return;
    }
    
    // Remove active class from all buttons
    document.querySelectorAll('.toolbar-btn').forEach(btn => {
      btn.classList.remove('active');
    });

    // Check current formatting state
    if (document.queryCommandState('bold')) {
      boldBtn.classList.add('active');
    }
    if (document.queryCommandState('italic')) {
      italicBtn.classList.add('active');
    }
    if (document.queryCommandState('underline')) {
      underlineBtn.classList.add('active');
    }
  }

  // Update toolbar on selection change
  contentEditor.addEventListener('mouseup', updateToolbarButtons);
  contentEditor.addEventListener('keyup', updateToolbarButtons);

  // Sync content editor with hidden textarea before form submit
  const form = document.querySelector('form');
  if (form) {
    form.addEventListener('submit', (e) => {
      contentTextarea.value = contentEditor.innerHTML;
      // Check if content is empty (only whitespace or placeholder)
      const textContent = contentEditor.textContent.trim();
      if (!textContent || textContent === contentEditor.getAttribute('placeholder')) {
        e.preventDefault();
        alert('Please write some content for your blog post.');
        return false;
      }
    });
  }

  // Handle placeholder
  contentEditor.addEventListener('focus', () => {
    const textContent = contentEditor.textContent.trim();
    if (textContent === '' || textContent === contentEditor.getAttribute('placeholder')) {
      contentEditor.innerHTML = '';
    }
  });

  contentEditor.addEventListener('blur', () => {
    const textContent = contentEditor.textContent.trim();
    if (textContent === '') {
      contentEditor.innerHTML = '';
    }
  });
});

