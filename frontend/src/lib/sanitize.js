import DOMPurify from "dompurify";

// Centralised sanitizer — used everywhere we render markdown-rendered HTML.
export const sanitize = (html) =>
  DOMPurify.sanitize(html, {
    ALLOWED_TAGS: [
      "p", "br", "strong", "em", "b", "i", "u",
      "h1", "h2", "h3", "h4",
      "ul", "ol", "li",
      "code", "pre",
      "table", "thead", "tbody", "tr", "th", "td",
      "blockquote", "hr",
    ],
    ALLOWED_ATTR: [],
  });
