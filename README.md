# Elijah T. Cady’s personal website

A static website for GitHub Pages. Open `index.html` to preview it. No dependencies or build step are needed to serve the site.

## Publish

1. For a personal site at `https://USERNAME.github.io/`, create the GitHub repository `USERNAME.github.io`. For an existing project repository, use `https://USERNAME.github.io/REPOSITORY/`.
2. Run `python3 configure_url.py https://USERNAME.github.io/` with the actual public site URL. This sets the canonical URL, social metadata, sitemap, and 404 home link. It also generates robots.txt for a domain-root deployment. You can rerun the command when the URL changes.
3. Commit the generated files and site source at the root of the repository’s `main` branch. Include the hidden `.nojekyll` file.
4. In GitHub, open **Settings → Pages**. Under **Build and deployment**, choose **Deploy from a branch**, then **main** and **/ (root)**. Save.
5. Once GitHub reports a successful deployment, open its public HTTPS URL and check the homepage, sitemap, and a nonexistent path. If you manage the site in Google Search Console, verify the URL-prefix property and submit `sitemap.xml`.

[GitHub Pages publishing documentation](https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site)

## Editorial notes

The work descriptions use the supplied background and project context. Before adding metrics, get figures cleared for public use. Berkeley is described as program acceptance. Update the wording if enrollment or completion is confirmed. A headshot, LinkedIn profile, and approved publication contact can be added once provided.
