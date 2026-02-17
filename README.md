# Three Login Pages (Admin / User / Guest)

This small scaffold contains three separate login pages:

- admin_login.html — login page for admin
- user_login.html — login page for regular user
- guest_login.html — login page for guest

Each page uses `styles.css` and `app.js` (client-side credential check). The demo credentials are:

- Admin: `admin` / `admin123`
- User: `user` / `user123`
- Guest: `guest` / `guest123`

Run locally:

Using Python 3 (serve current dir on port 8000):

```bash
python -m http.server 8000
```

Then open in a browser:

http://localhost:8000/admin_login.html

Or open the HTML files directly in your browser (no server required for static demo).

If you want I can wire these pages to a backend or add form validation/encryption.