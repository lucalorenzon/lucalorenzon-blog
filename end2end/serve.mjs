// A small static file server for the browser tests: it serves ../target/site
// (the built site) on 127.0.0.1, at the port named by the PORT environment
// variable. Playwright starts it through `npm run start` (see webServer in
// playwright.config.ts).
//
// Why it exists: the Playwright 1.66 container image no longer has python3,
// which the tests used to start `python3 -m http.server`. Node is always
// there, and the standard library is enough, so no dependency is added.
// Why: docs/board/cards/serve-the-browser-tests-without-python.md
//
// Rules:
//  - GET and HEAD only; any other method answers 405.
//  - A folder address serves the folder's index.html. A folder address
//    without the final slash (`/style-guide`) is redirected with 301 to the
//    slash form (as Python's server did), so relative links keep working.
//  - Nothing outside the site folder is ever read: a path with `..`, an
//    encoded slash or backslash, a NUL byte or a broken percent-encoding is
//    refused with 400, and the real path (symbolic links followed) of what
//    is found must lie inside the site folder, or the answer is 404.
//  - Content types: the kinds of file the site holds; any other kind is
//    application/octet-stream (the browser test of the server fails if the
//    site holds a kind not listed here).

import { createReadStream } from 'node:fs';
import { realpath, stat } from 'node:fs/promises';
import { createServer } from 'node:http';
import { dirname, extname, join, resolve, sep } from 'node:path';
import { fileURLToPath } from 'node:url';

/** @type {Record<string, string>} */
const CONTENT_TYPES = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.xml': 'application/xml',
  '.txt': 'text/plain; charset=utf-8',
  '.ico': 'image/x-icon',
  '.webp': 'image/webp',
  '.woff2': 'font/woff2',
  '.md': 'text/markdown; charset=utf-8',
};

const rawPort = process.env.PORT ?? '';
const port = Number(rawPort);
if (!/^\d+$/.test(rawPort) || !Number.isInteger(port) || port < 1 || port > 65535) {
  console.error(`serve.mjs: the PORT environment variable must be a port number from 1 to 65535, got "${rawPort}".`);
  process.exit(1);
}

const siteFolder = await realpath(resolve(dirname(fileURLToPath(import.meta.url)), '../target/site'));

/**
 * @param {import('node:http').ServerResponse} response
 * @param {number} status
 * @param {string} message
 * @param {Record<string, string>} [headers]
 */
function reply(response, status, message, headers = {}) {
  response.writeHead(status, { 'Content-Type': 'text/plain; charset=utf-8', ...headers });
  response.end(`${message}\n`);
}

/**
 * The segments of the request's path, or null when the path is refused.
 * @param {string | undefined} target
 * @returns {string[] | null}
 */
function segmentsOf(target) {
  if (target === undefined || !target.startsWith('/')) return null;
  const rawPath = target.split(/[?#]/)[0];
  if (rawPath.includes('\\') || /%2f|%5c|%00/i.test(rawPath)) return null;
  /** @type {string[]} */
  const segments = [];
  for (const raw of rawPath.split('/')) {
    let part;
    try {
      part = decodeURIComponent(raw);
    } catch {
      return null;
    }
    if (part.includes('\0') || part.includes('\\') || part === '..') return null;
    if (part !== '' && part !== '.') segments.push(part);
  }
  return segments;
}

const server = createServer(async (request, response) => {
  try {
    if (request.method !== 'GET' && request.method !== 'HEAD') {
      return reply(response, 405, 'Method not allowed', { Allow: 'GET, HEAD' });
    }
    const segments = segmentsOf(request.url);
    if (segments === null) return reply(response, 400, 'Bad request');

    let file;
    try {
      file = await realpath(join(siteFolder, ...segments));
    } catch {
      return reply(response, 404, 'Not found');
    }
    if (file !== siteFolder && !file.startsWith(siteFolder + sep)) return reply(response, 404, 'Not found');

    let info = await stat(file);
    if (info.isDirectory()) {
      const rawPath = (request.url ?? '/').split(/[?#]/)[0];
      if (!rawPath.endsWith('/')) {
        // Built from the decoded segments, never from the raw target: a path
        // that starts with two slashes must not become an address of another host.
        const query = request.url?.includes('?') ? `?${request.url.split('?').slice(1).join('?').split('#')[0]}` : '';
        const location = `/${segments.map(encodeURIComponent).join('/')}/${query}`;
        return reply(response, 301, 'Moved permanently', { Location: location });
      }
      try {
        file = await realpath(join(file, 'index.html'));
        info = await stat(file);
      } catch {
        return reply(response, 404, 'Not found');
      }
      if (!file.startsWith(siteFolder + sep) || !info.isFile()) return reply(response, 404, 'Not found');
    } else if (!info.isFile()) {
      return reply(response, 404, 'Not found');
    }

    response.writeHead(200, {
      'Content-Type': CONTENT_TYPES[extname(file).toLowerCase()] ?? 'application/octet-stream',
      'Content-Length': String(info.size),
    });
    if (request.method === 'HEAD') return response.end();
    createReadStream(file)
      .on('error', () => response.destroy())
      .pipe(response);
  } catch {
    if (!response.headersSent) reply(response, 500, 'Internal server error');
    else response.destroy();
  }
});

server.listen(port, '127.0.0.1', () => {
  console.log(`serve.mjs: serving ${siteFolder} at http://127.0.0.1:${port}/`);
});
