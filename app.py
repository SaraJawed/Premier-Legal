from flask import Flask, render_template, request, redirect, url_for, flash
import json
from datetime import datetime

app = Flask(__name__)
app.secret_key = 'your-secret-key-here'  # Change this in production

# Sample blog posts data
BLOG_POSTS = [
    {
        "id": 1,
        "title": "Understanding Your Rights in Personal Injury Cases",
        "excerpt": "Learn about your legal rights and what to expect when filing a personal injury claim.",
        "content": "When you've been injured due to someone else's negligence, it's crucial to understand your rights and the legal process ahead...",
        "author": "Sarah Johnson",
        "date": "2024-01-15",
        "category": "Personal Injury"
    },
    {
        "id": 2,
        "title": "Corporate Law Updates: Recent Changes in Business Regulations",
        "excerpt": "Stay informed about the latest changes in corporate law that may affect your business.",
        "content": "The corporate legal landscape continues to evolve with new regulations and compliance requirements...",
        "author": "Michael Chen",
        "date": "2024-01-10",
        "category": "Corporate Law"
    },
    {
        "id": 3,
        "title": "Family Law: Navigating Divorce Proceedings",
        "excerpt": "A comprehensive guide to understanding divorce proceedings and protecting your interests.",
        "content": "Divorce can be one of the most challenging experiences in life. Understanding the legal process...",
        "author": "Emily Rodriguez",
        "date": "2024-01-05",
        "category": "Family Law"
    },
    {
        "id": 4,
        "title": "Real Estate Law: Key Considerations for Property Buyers",
        "excerpt": "Essential legal considerations every property buyer should know before closing the deal.",
        "content": "Buying real estate involves numerous legal complexities that require careful attention...",
        "author": "David Thompson",
        "date": "2024-01-01",
        "category": "Real Estate"
    }
]

# Sample testimonials
TESTIMONIALS = [
    {
        "name": "John Smith",
        "text": "Excellent legal representation. The team was professional, knowledgeable, and helped me achieve a favorable outcome.",
        "case_type": "Personal Injury"
    },
    {
        "name": "Maria Garcia",
        "text": "Outstanding service during my divorce proceedings. They made a difficult time much more manageable.",
        "case_type": "Family Law"
    },
    {
        "name": "Robert Wilson",
        "text": "Corporate law expertise at its finest. They helped us navigate complex business regulations with ease.",
        "case_type": "Corporate Law"
    }
]

@app.route('/')
def home():
    return render_template('home.html', testimonials=TESTIMONIALS)

@app.route('/about')
def about():
    return render_template('about.html')

@app.route('/practice-areas')
def practice_areas():
    return render_template('practice_areas.html')

@app.route('/blog')
def blog():
    return render_template('blog.html', posts=BLOG_POSTS)

@app.route('/blog/<int:post_id>')
def blog_post(post_id):
    post = next((p for p in BLOG_POSTS if p['id'] == post_id), None)
    if not post:
        flash('Blog post not found', 'error')
        return redirect(url_for('blog'))
    return render_template('blog_post.html', post=post)

@app.route('/contact', methods=['GET', 'POST'])
def contact():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        message = request.form.get('message')
        
        # Print to console for demo purposes
        print(f"Contact Form Submission:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Message: {message}")
        print(f"Timestamp: {datetime.now()}")
        print("-" * 50)
        
        flash('Thank you for your message! We will get back to you soon.', 'success')
        return redirect(url_for('contact'))
    
    return render_template('contact.html')

@app.route('/consultation', methods=['GET', 'POST'])
def consultation():
    if request.method == 'POST':
        name = request.form.get('name')
        email = request.form.get('email')
        phone = request.form.get('phone')
        practice_area = request.form.get('practice_area')
        message = request.form.get('message')
        
        # Print to console for demo purposes
        print(f"Consultation Request:")
        print(f"Name: {name}")
        print(f"Email: {email}")
        print(f"Phone: {phone}")
        print(f"Practice Area: {practice_area}")
        print(f"Message: {message}")
        print(f"Timestamp: {datetime.now()}")
        print("-" * 50)
        
        flash('Your consultation request has been submitted! We will contact you within 24 hours.', 'success')
        return redirect(url_for('consultation'))
    
    return render_template('consultation.html')

if __name__ == '__main__':
    app.run(debug=True)
