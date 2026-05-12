/* GeeksforGeeks Mock - JavaScript */

document.addEventListener('DOMContentLoaded', function() {

    // ============================================================
    // CODE TAB SWITCHING
    // ============================================================
    const codeTabs = document.querySelectorAll('.code-tab');
    codeTabs.forEach(tab => {
        tab.addEventListener('click', function() {
            const target = this.dataset.tab;
            const section = this.closest('.code-section');

            // Remove active from all tabs in this section
            section.querySelectorAll('.code-tab').forEach(t => t.classList.remove('active'));
            section.querySelectorAll('.code-panel').forEach(p => p.classList.remove('active'));

            // Activate clicked tab
            this.classList.add('active');
            section.querySelector(`.code-panel[data-panel="${target}"]`).classList.add('active');
        });
    });

    // ============================================================
    // COPY CODE BUTTON
    // ============================================================
    const copyBtns = document.querySelectorAll('.copy-btn');
    copyBtns.forEach(btn => {
        btn.addEventListener('click', function() {
            const panel = this.closest('.code-panel');
            const code = panel.querySelector('pre').textContent;

            navigator.clipboard.writeText(code).then(() => {
                const originalText = this.textContent;
                this.textContent = 'Copied!';
                this.style.color = '#2f8d46';
                setTimeout(() => {
                    this.textContent = originalText;
                    this.style.color = '';
                }, 2000);
            }).catch(() => {
                // Fallback for older browsers
                const textArea = document.createElement('textarea');
                textArea.value = code;
                document.body.appendChild(textArea);
                textArea.select();
                document.execCommand('copy');
                document.body.removeChild(textArea);

                const originalText = this.textContent;
                this.textContent = 'Copied!';
                setTimeout(() => { this.textContent = originalText; }, 2000);
            });
        });
    });

    // ============================================================
    // LIKE ARTICLE
    // ============================================================
    const likeBtn = document.getElementById('like-btn');
    if (likeBtn) {
        likeBtn.addEventListener('click', function() {
            const articleId = this.dataset.articleId;
            fetch(`/api/like-article/${articleId}`, { method: 'POST' })
                .then(res => res.json())
                .then(data => {
                    if (data.likes !== undefined) {
                        document.getElementById('like-count').textContent = data.likes;
                        this.classList.add('liked');
                    }
                })
                .catch(err => console.error('Error liking article:', err));
        });
    }

    // ============================================================
    // ADD COMMENT
    // ============================================================
    const commentForm = document.getElementById('comment-form');
    if (commentForm) {
        commentForm.addEventListener('submit', function(e) {
            e.preventDefault();
            const articleId = this.dataset.articleId;
            const username = this.querySelector('#comment-username').value.trim();
            const content = this.querySelector('#comment-content').value.trim();

            if (!username || !content) {
                alert('Please fill in both username and comment.');
                return;
            }

            fetch(`/api/comment/${articleId}`, {
                method: 'POST',
                headers: { 'Content-Type': 'application/json' },
                body: JSON.stringify({ username, content })
            })
            .then(res => res.json())
            .then(data => {
                if (data.success) {
                    // Add comment to the page
                    const commentsContainer = document.getElementById('comments-list');
                    const initial = username.charAt(0).toUpperCase();
                    const commentHtml = `
                        <div class="comment">
                            <div class="comment-header">
                                <div class="comment-avatar">${initial}</div>
                                <div>
                                    <div class="comment-username">${escapeHtml(username)}</div>
                                    <div class="comment-date">Just now</div>
                                </div>
                            </div>
                            <div class="comment-body">${escapeHtml(content)}</div>
                        </div>
                    `;
                    commentsContainer.insertAdjacentHTML('afterbegin', commentHtml);

                    // Clear form
                    this.querySelector('#comment-username').value = '';
                    this.querySelector('#comment-content').value = '';
                }
            })
            .catch(err => console.error('Error adding comment:', err));
        });
    }

    // ============================================================
    // SEARCH SUGGESTIONS
    // ============================================================
    const searchInput = document.getElementById('search-input');
    const suggestionsBox = document.getElementById('search-suggestions');

    if (searchInput && suggestionsBox) {
        let debounceTimer;

        searchInput.addEventListener('input', function() {
            clearTimeout(debounceTimer);
            const query = this.value.trim();

            if (query.length < 2) {
                suggestionsBox.classList.remove('active');
                return;
            }

            debounceTimer = setTimeout(() => {
                fetch(`/api/search-suggest?q=${encodeURIComponent(query)}`)
                    .then(res => res.json())
                    .then(suggestions => {
                        if (suggestions.length === 0) {
                            suggestionsBox.classList.remove('active');
                            return;
                        }

                        suggestionsBox.innerHTML = suggestions.map(s => `
                            <a href="${s.url}" class="search-suggestion-item">
                                <span class="suggestion-type">${s.type}</span>
                                <span>${escapeHtml(s.title)}</span>
                            </a>
                        `).join('');
                        suggestionsBox.classList.add('active');
                    })
                    .catch(() => suggestionsBox.classList.remove('active'));
            }, 300);
        });

        // Close suggestions when clicking outside
        document.addEventListener('click', function(e) {
            if (!e.target.closest('.search-box')) {
                suggestionsBox.classList.remove('active');
            }
        });
    }

    // ============================================================
    // PROBLEM FILTERS
    // ============================================================
    const filterSelects = document.querySelectorAll('.filter-select');
    filterSelects.forEach(select => {
        select.addEventListener('change', function() {
            const form = this.closest('form');
            if (form) form.submit();
        });
    });

});

// ============================================================
// UTILITY FUNCTIONS
// ============================================================
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}
