/**
 * Tiny markdown renderer — enough for our content (headings, bold, code, lists, tables).
 * No external library to avoid bloat.
 */
function escapeHtml(s) {
  return s
    .replace(/&/g, "&amp;")
    .replace(/</g, "&lt;")
    .replace(/>/g, "&gt;");
}

export function renderMarkdown(src) {
  if (!src) return "";
  const lines = src.split("\n");
  const out = [];
  let inCode = false;
  let inTable = false;
  let inList = false;

  const closeList = () => {
    if (inList) {
      out.push("</ul>");
      inList = false;
    }
  };
  const closeTable = () => {
    if (inTable) {
      out.push("</tbody></table>");
      inTable = false;
    }
  };

  for (let i = 0; i < lines.length; i++) {
    const line = lines[i];

    // Fenced code blocks
    if (line.startsWith("```")) {
      closeList();
      closeTable();
      if (!inCode) {
        out.push("<pre><code>");
        inCode = true;
      } else {
        out.push("</code></pre>");
        inCode = false;
      }
      continue;
    }
    if (inCode) {
      out.push(escapeHtml(line));
      out.push("\n");
      continue;
    }

    // Tables (simple pipe syntax)
    if (line.includes("|") && /\|/.test(line) && lines[i + 1] && /^[\s|:-]+$/.test(lines[i + 1])) {
      closeList();
      const headers = line.split("|").map((c) => c.trim()).filter(Boolean);
      out.push("<table><thead><tr>");
      headers.forEach((h) => out.push(`<th>${escapeHtml(h)}</th>`));
      out.push("</tr></thead><tbody>");
      inTable = true;
      i++; // skip separator
      continue;
    }
    if (inTable) {
      if (line.includes("|") && line.trim()) {
        const cells = line.split("|").map((c) => c.trim()).filter((_, idx, arr) => idx > 0 || arr[0] !== "");
        const filtered = line.split("|").map((c) => c.trim());
        // drop leading/trailing empty
        if (filtered[0] === "") filtered.shift();
        if (filtered[filtered.length - 1] === "") filtered.pop();
        out.push("<tr>");
        filtered.forEach((c) => out.push(`<td>${inlineFormat(c)}</td>`));
        out.push("</tr>");
        continue;
      } else {
        closeTable();
      }
    }

    // Headings
    if (line.startsWith("### ")) {
      closeList();
      out.push(`<h3>${inlineFormat(line.slice(4))}</h3>`);
      continue;
    }
    if (line.startsWith("## ")) {
      closeList();
      out.push(`<h2>${inlineFormat(line.slice(3))}</h2>`);
      continue;
    }
    if (line.startsWith("# ")) {
      closeList();
      out.push(`<h1>${inlineFormat(line.slice(2))}</h1>`);
      continue;
    }

    // List items
    if (/^\s*[-*]\s+/.test(line)) {
      if (!inList) {
        out.push("<ul>");
        inList = true;
      }
      out.push(`<li>${inlineFormat(line.replace(/^\s*[-*]\s+/, ""))}</li>`);
      continue;
    } else if (inList && line.trim() === "") {
      closeList();
      continue;
    }

    if (line.trim() === "") {
      closeList();
      out.push("");
      continue;
    }

    out.push(`<p>${inlineFormat(line)}</p>`);
  }
  closeList();
  closeTable();
  if (inCode) out.push("</code></pre>");
  return out.join("\n");
}

function inlineFormat(s) {
  let r = escapeHtml(s);
  r = r.replace(/`([^`]+)`/g, "<code>$1</code>");
  r = r.replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>");
  return r;
}
