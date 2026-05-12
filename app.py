"""
GeeksforGeeks Mock - Flask Application
A mock implementation of GeeksforGeeks for testing and development.
"""

import sqlite3
import os
from flask import Flask, render_template, request, jsonify, g, redirect, url_for

app = Flask(__name__)
app.config['SECRET_KEY'] = 'geeksforgeeks-mock-secret-key'

DATABASE = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database', 'geeksforgeeks.db')


def get_db():
    """Get database connection for current request."""
    if 'db' not in g:
        g.db = sqlite3.connect(DATABASE)
        g.db.row_factory = sqlite3.Row
        g.db.execute("PRAGMA foreign_keys = ON")
    return g.db


@app.teardown_appcontext
def close_db(exception):
    """Close database connection at end of request."""
    db = g.pop('db', None)
    if db is not None:
        db.close()


def init_db():
    """Initialize database from schema."""
    os.makedirs(os.path.dirname(DATABASE), exist_ok=True)
    db = sqlite3.connect(DATABASE)
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'database', 'schema.sql'), 'r') as f:
        db.executescript(f.read())
    db.close()


# ============================================================
# ROUTES
# ============================================================

@app.route('/')
def home():
    """Home page with featured articles and categories."""
    db = get_db()
    categories = db.execute('SELECT * FROM categories ORDER BY article_count DESC').fetchall()
    recent_articles = db.execute(
        'SELECT a.*, c.name as category_name, c.slug as category_slug '
        'FROM articles a JOIN categories c ON a.category_id = c.id '
        'ORDER BY a.created_at DESC LIMIT 10'
    ).fetchall()
    popular_articles = db.execute(
        'SELECT a.*, c.name as category_name, c.slug as category_slug '
        'FROM articles a JOIN categories c ON a.category_id = c.id '
        'ORDER BY a.views DESC LIMIT 5'
    ).fetchall()
    return render_template('home.html',
                           categories=categories,
                           recent_articles=recent_articles,
                           popular_articles=popular_articles)


@app.route('/category/<slug>')
def category(slug):
    """Category page listing all articles in a category."""
    db = get_db()
    cat = db.execute('SELECT * FROM categories WHERE slug = ?', (slug,)).fetchone()
    if not cat:
        return render_template('404.html', message='Category not found'), 404

    page = request.args.get('page', 1, type=int)
    per_page = 15
    offset = (page - 1) * per_page

    articles = db.execute(
        'SELECT * FROM articles WHERE category_id = ? ORDER BY created_at DESC LIMIT ? OFFSET ?',
        (cat['id'], per_page, offset)
    ).fetchall()

    total = db.execute(
        'SELECT COUNT(*) FROM articles WHERE category_id = ?', (cat['id'],)
    ).fetchone()[0]

    total_pages = (total + per_page - 1) // per_page

    return render_template('category.html',
                           category=cat,
                           articles=articles,
                           page=page,
                           total_pages=total_pages)


@app.route('/article/<slug>')
def article(slug):
    """Article detail page."""
    db = get_db()
    art = db.execute(
        'SELECT a.*, c.name as category_name, c.slug as category_slug '
        'FROM articles a JOIN categories c ON a.category_id = c.id '
        'WHERE a.slug = ?', (slug,)
    ).fetchone()
    if not art:
        return render_template('404.html', message='Article not found'), 404

    # Increment views
    db.execute('UPDATE articles SET views = views + 1 WHERE id = ?', (art['id'],))
    db.commit()

    # Get comments
    comments = db.execute(
        'SELECT * FROM comments WHERE article_id = ? ORDER BY created_at DESC',
        (art['id'],)
    ).fetchall()

    # Get related articles
    related = db.execute(
        'SELECT a.title, a.slug, a.difficulty FROM articles a '
        'JOIN related_articles ra ON a.id = ra.related_article_id '
        'WHERE ra.article_id = ?', (art['id'],)
    ).fetchall()

    return render_template('article.html',
                           article=art,
                           comments=comments,
                           related=related)


@app.route('/practice')
def practice():
    """Practice problems listing page."""
    db = get_db()

    difficulty = request.args.get('difficulty', '')
    tag = request.args.get('tag', '')
    page = request.args.get('page', 1, type=int)
    per_page = 20
    offset = (page - 1) * per_page

    query = 'SELECT * FROM problems WHERE 1=1'
    params = []

    if difficulty:
        query += ' AND difficulty = ?'
        params.append(difficulty)
    if tag:
        query += ' AND id IN (SELECT problem_id FROM problem_tags WHERE tag = ?)'
        params.append(tag)

    count_query = query.replace('SELECT *', 'SELECT COUNT(*)')
    total = db.execute(count_query, params).fetchone()[0]

    query += ' ORDER BY id LIMIT ? OFFSET ?'
    params.extend([per_page, offset])

    problems = db.execute(query, params).fetchall()
    total_pages = (total + per_page - 1) // per_page

    # Get all unique tags
    all_tags = db.execute('SELECT DISTINCT tag FROM problem_tags ORDER BY tag').fetchall()

    return render_template('practice.html',
                           problems=problems,
                           page=page,
                           total_pages=total_pages,
                           difficulty=difficulty,
                           tag=tag,
                           all_tags=all_tags)


@app.route('/problem/<slug>')
def problem(slug):
    """Problem detail page."""
    db = get_db()
    prob = db.execute('SELECT * FROM problems WHERE slug = ?', (slug,)).fetchone()
    if not prob:
        return render_template('404.html', message='Problem not found'), 404

    # Get tags
    tags = db.execute(
        'SELECT tag FROM problem_tags WHERE problem_id = ?', (prob['id'],)
    ).fetchall()

    return render_template('problem.html', problem=prob, tags=tags)


@app.route('/search')
def search():
    """Search articles and problems."""
    query = request.args.get('q', '').strip()
    if not query:
        return render_template('search.html', query='', articles=[], problems=[])

    db = get_db()
    search_term = f'%{query}%'

    articles = db.execute(
        'SELECT a.*, c.name as category_name, c.slug as category_slug '
        'FROM articles a JOIN categories c ON a.category_id = c.id '
        'WHERE a.title LIKE ? OR a.content LIKE ? '
        'ORDER BY a.views DESC LIMIT 20',
        (search_term, search_term)
    ).fetchall()

    problems = db.execute(
        'SELECT * FROM problems WHERE title LIKE ? OR problem_statement LIKE ? '
        'ORDER BY submissions DESC LIMIT 20',
        (search_term, search_term)
    ).fetchall()

    return render_template('search.html',
                           query=query,
                           articles=articles,
                           problems=problems)


# ============================================================
# API ENDPOINTS
# ============================================================

@app.route('/api/like-article/<int:article_id>', methods=['POST'])
def like_article(article_id):
    """Like an article (AJAX endpoint)."""
    db = get_db()
    db.execute('UPDATE articles SET likes = likes + 1 WHERE id = ?', (article_id,))
    db.commit()
    result = db.execute('SELECT likes FROM articles WHERE id = ?', (article_id,)).fetchone()
    if result:
        return jsonify({'likes': result['likes']})
    return jsonify({'error': 'Article not found'}), 404


@app.route('/api/comment/<int:article_id>', methods=['POST'])
def add_comment(article_id):
    """Add a comment to an article (AJAX endpoint)."""
    data = request.get_json()
    if not data or not data.get('username') or not data.get('content'):
        return jsonify({'error': 'Username and content are required'}), 400

    db = get_db()
    db.execute(
        'INSERT INTO comments (article_id, username, content) VALUES (?, ?, ?)',
        (article_id, data['username'], data['content'])
    )
    db.commit()
    return jsonify({'success': True, 'message': 'Comment added'})


@app.route('/api/search-suggest')
def search_suggest():
    """Search suggestions for autocomplete."""
    query = request.args.get('q', '').strip()
    if len(query) < 2:
        return jsonify([])

    db = get_db()
    search_term = f'%{query}%'
    articles = db.execute(
        'SELECT title, slug FROM articles WHERE title LIKE ? LIMIT 5',
        (search_term,)
    ).fetchall()
    problems = db.execute(
        'SELECT title, slug FROM problems WHERE title LIKE ? LIMIT 5',
        (search_term,)
    ).fetchall()

    suggestions = []
    for a in articles:
        suggestions.append({'title': a['title'], 'url': f'/article/{a["slug"]}', 'type': 'article'})
    for p in problems:
        suggestions.append({'title': p['title'], 'url': f'/problem/{p["slug"]}', 'type': 'problem'})

    return jsonify(suggestions)


# ============================================================
# ENV SUPPORT ROUTES (hidden)
# ============================================================

@app.route('/env/reset')
def env_reset():
    """Reset database to seed state."""
    import subprocess
    result = subprocess.run(
        ['python', 'seed_data.py'],
        cwd=os.path.dirname(os.path.abspath(__file__)),
        capture_output=True, text=True
    )
    if result.returncode == 0:
        return jsonify({'status': 'ok', 'message': 'Database reset to seed state'})
    return jsonify({'status': 'error', 'message': result.stderr}), 500


@app.route('/env/state')
def env_state():
    """Return current database state as JSON."""
    db = get_db()
    articles = db.execute('SELECT id, title, slug, views, likes FROM articles').fetchall()
    problems = db.execute('SELECT id, title, slug, is_solved, submissions FROM problems').fetchall()
    comments = db.execute('SELECT id, article_id, username, content FROM comments').fetchall()
    categories = db.execute('SELECT id, name, slug FROM categories').fetchall()
    return jsonify({
        'categories': [dict(c) for c in categories],
        'articles': [dict(a) for a in articles],
        'problems': [dict(p) for p in problems],
        'comments': [dict(c) for c in comments],
        'total_articles': len(articles),
        'total_problems': len(problems),
        'total_comments': len(comments)
    })


@app.route('/env/set_state', methods=['POST'])
def env_set_state():
    """Set specific state values."""
    data = request.get_json()
    db = get_db()
    if 'solve_problem' in data:
        db.execute('UPDATE problems SET is_solved = 1 WHERE slug = ?', (data['solve_problem'],))
        db.commit()
    if 'unsolve_problem' in data:
        db.execute('UPDATE problems SET is_solved = 0 WHERE slug = ?', (data['unsolve_problem'],))
        db.commit()
    if 'like_article' in data:
        db.execute('UPDATE articles SET likes = likes + 1 WHERE slug = ?', (data['like_article'],))
        db.commit()
    if 'add_comment' in data:
        c = data['add_comment']
        db.execute('INSERT INTO comments (article_id, username, content) VALUES (?, ?, ?)',
                   (c['article_id'], c['username'], c['content']))
        db.commit()
    return jsonify({'status': 'ok'})


# ============================================================
# ERROR HANDLERS
# ============================================================

@app.errorhandler(404)
def not_found(e):
    return render_template('404.html', message='Page not found'), 404


@app.errorhandler(500)
def server_error(e):
    return render_template('404.html', message='Internal server error'), 500


# ============================================================
# MAIN
# ============================================================

if __name__ == '__main__':
    if not os.path.exists(DATABASE):
        print("Initializing database...")
        init_db()
        print("Database initialized. Run seed_data.py to populate with sample data.")
    app.run(host='0.0.0.0', port=5000, debug=True)
