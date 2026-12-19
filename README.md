# Personal profile card

Open index.html directly in a modern browser. Everything is embedded. No runtime dependencies or network requests are needed.

Edit profile.json with your public details and three skills. Run `python3 build.py` from this folder to regenerate index.html. The build uses the Python standard library. Edit src/page.html for markup, alpine.svg for artwork, theme.css for colors and card.css for layout. theme.js handles preferences before first paint. contact.js reads the rendered fields for clipboard and vCard actions.

For automated checks use Python 3.10+ and run the following from this folder.

    python3 -m pip install playwright
    python3 -m playwright install chromium
    python3 build.py
    python3 test.py

Tests use a temporary loopback server, check five viewport widths and regenerate light.png and dark.png. They cover keyboard theme switching, reload persistence, clipboard and storage restrictions and downloaded contact data. Browser policies can restrict file URL storage and clipboard access. Copy manually using the selected address if prompted.
