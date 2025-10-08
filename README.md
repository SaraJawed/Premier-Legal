# Law Firm Website

A professional, modern, and responsive website for a law firm built with HTML, CSS, and Python Flask framework.

## Features

- **Responsive Design**: Works perfectly on desktop, tablet, and mobile devices
- **Modern UI**: Clean, minimalist design with navy, white, and gold color scheme
- **Multiple Pages**: Home, About Us, Practice Areas, Blog, Contact, and Consultation
- **Dynamic Blog**: Blog posts loaded from Python data structures
- **Contact Forms**: Functional contact and consultation forms with Flask backend
- **SEO Optimized**: Meta tags and semantic HTML structure
- **Interactive Elements**: Smooth scrolling, form validation, and animations

## Pages

1. **Home**: Hero section, practice areas overview, why choose us, testimonials
2. **About Us**: Firm overview, core values, team members, awards
3. **Practice Areas**: Detailed information about legal services offered
4. **Blog**: Dynamic blog posts with individual post pages
5. **Contact**: Contact form and firm information
6. **Consultation**: Book a consultation form

## Practice Areas Covered

- Personal Injury Law
- Family Law
- Corporate Law
- Real Estate Law
- Criminal Defense
- Estate Planning

## Technology Stack

- **Backend**: Python Flask
- **Frontend**: HTML5, CSS3 (Flexbox/Grid), JavaScript
- **Styling**: Custom CSS with modern design principles
- **Icons**: Font Awesome
- **Fonts**: Google Fonts (Playfair Display, Inter)

## Installation & Setup

1. **Clone or download the project files**

2. **Install Python dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

3. **Run the Flask application**:
   ```bash
   python app.py
   ```

4. **Open your browser and visit**:
   ```
   http://localhost:5000
   ```

## Project Structure

```
law-firm-website/
├── app.py                 # Flask application
├── requirements.txt       # Python dependencies
├── README.md             # This file
├── templates/            # HTML templates
│   ├── base.html         # Base template
│   ├── home.html         # Home page
│   ├── about.html        # About page
│   ├── practice_areas.html # Practice areas page
│   ├── blog.html         # Blog listing page
│   ├── blog_post.html    # Individual blog post
│   ├── contact.html      # Contact page
│   └── consultation.html # Consultation page
└── static/               # Static files
    ├── css/
    │   └── style.css     # Main stylesheet
    └── js/
        └── script.js     # JavaScript functionality
```

## Features in Detail

### Responsive Navigation
- Fixed header with smooth scrolling
- Mobile-friendly hamburger menu
- Active page highlighting

### Form Handling
- Contact form with validation
- Consultation booking form
- Form submissions logged to console (for demo)
- Client-side validation with real-time feedback

### Blog System
- Dynamic blog posts from Python data
- Individual blog post pages
- Related posts sidebar
- Social sharing buttons

### Design Elements
- Modern color palette (navy, white, gold)
- Smooth animations and transitions
- Card-based layouts
- Professional typography
- Consistent spacing and alignment

### Interactive Features
- Smooth scrolling navigation
- Form validation
- Flash message system
- Back-to-top button
- Intersection observer animations
- Mobile menu toggle

## Customization

### Colors
The color scheme can be easily customized by modifying the CSS variables in `static/css/style.css`:

```css
:root {
    --navy: #1a365d;
    --gold: #d4af37;
    --white: #ffffff;
    /* ... other colors */
}
```

### Content
- **Blog Posts**: Edit the `BLOG_POSTS` list in `app.py`
- **Team Members**: Modify the team section in `templates/about.html`
- **Practice Areas**: Update the practice areas in `templates/practice_areas.html`
- **Contact Information**: Update contact details in templates and CSS

### Adding New Pages
1. Create a new HTML template in the `templates/` folder
2. Add a new route in `app.py`
3. Update the navigation menu in `base.html`

## Browser Support

- Chrome (latest)
- Firefox (latest)
- Safari (latest)
- Edge (latest)
- Mobile browsers (iOS Safari, Chrome Mobile)

## Performance Features

- Optimized CSS with efficient selectors
- Minimal JavaScript for fast loading
- Responsive images (when added)
- Smooth animations using CSS transitions
- Lazy loading support for images

## SEO Features

- Semantic HTML5 structure
- Meta tags for description and keywords
- Proper heading hierarchy
- Alt text support for images
- Clean, crawlable URLs

## Future Enhancements

- Database integration (SQLite/PostgreSQL)
- Admin panel for content management
- Email integration for contact forms
- Image gallery
- Client portal
- Online payment integration
- Multi-language support

## License

This project is created for educational and demonstration purposes. Feel free to use and modify as needed.

## Support

For questions or issues, please refer to the Flask documentation or create an issue in the project repository.
