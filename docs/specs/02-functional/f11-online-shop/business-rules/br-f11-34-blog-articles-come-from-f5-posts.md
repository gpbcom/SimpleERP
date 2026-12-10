🏠 [Specs](../../../README.md) › 🧩 [Functional capabilities](../../README.md) ›
🛍️ [F11 Online shop (plugin)](../README.md) › 📏 [Business rules](README.md) ›
📏 BR-F11-34 Blog articles come from F5 posts

# 📏 BR-F11-34 Blog articles come from F5 posts

**Status:** ✅ specified

## Statement

A blog article is created from a post published in F5 with its text, images and date. A post written with AI help keeps
its label on the article, and an article whose post is removed in F5 is unpublished from the blog at the next
publication. An article may also be written directly in the editor.

## Why

Marketing writes once (D475); readers are told when content was written with AI help (CR-FR-056). It absorbs BR-F18-15
for every edition ([D599](../../../06-decisions/foundations/d599-answers-of-2026-12-10-on-the-remaining-gaps.md), point
2).

## Examples

| Case | Result |
|---|---|
| F5 post "Winter menu" published | passes: a blog article on the preview |
| Post written with AI help | passes: the article shows "written with AI help" |
| Post deleted in F5 | passes: the article is removed at the next publication |
| An article typed in the editor | passes: no post, no label |

## Applies to

- [UC-F11-01 Build and design the website](../use-cases/01-build-the-shop/uc-f11-01-build-and-design-the-website.md)
- [E-F11-02 Web page](../data/e-f11-02-web-page.md)
- [BR-F18-15 Blog articles come from F5
  posts](../../f18-hosted-websites-and-domains/business-rules/br-f18-15-blog-articles-come-from-f5-posts.md): merged
  into this rule
- [UC-F18-21 Publish a blog fed by F5
  posts](../../f18-hosted-websites-and-domains/use-cases/06-content-and-search/uc-f18-21-publish-a-blog-fed-by-f5-posts.md):
  merged into UC-F11-01

## Exceptions

None.

## Configurable

No.

## Open questions

None.

---

⬅️ [BR-F11-33 Search basics come from public data only](br-f11-33-search-basics-come-from-public-data-only.md) · ⬆️ [Up](README.md)
