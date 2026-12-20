import { expect, test } from '@playwright/test';
import { readFileSync, readdirSync } from 'node:fs';
import { request } from 'node:http';
import { createConnection } from 'node:net';
import { networkInterfaces } from 'node:os';
import { extname, join, resolve } from 'node:path';
import { live } from './support';

// Why these tests exist: the browser tests run on a server of our own,
// end2end/serve.mjs, instead of Python's (card:
// docs/board/cards/serve-the-browser-tests-without-python.md). A server that
// answered wrongly would make every other test say something false, or would
// read files outside the site. They run in the light project only (the dark
// one runs @colours tests, the other is Lighthouse's) and not on the live
// site, where the server is GitHub's.

const SITE = resolve(__dirname, '../../target/site');
const ROOT = resolve(__dirname, '../..');

// What serve.mjs must answer for each kind of file the site holds. Written
// again here on purpose: the test checks the server against a second copy.
const EXPECTED_TYPES: Record<string, string> = {
  '.html': 'text/html; charset=utf-8',
  '.css': 'text/css; charset=utf-8',
  '.xml': 'application/xml',
  '.txt': 'text/plain; charset=utf-8',
  '.ico': 'image/x-icon',
  '.webp': 'image/webp',
  '.woff2': 'font/woff2',
  '.md': 'text/markdown; charset=utf-8',
};

const filesOf = (folder: string): string[] =>
  readdirSync(folder, { withFileTypes: true }).flatMap((entry) =>
    entry.isDirectory() ? filesOf(join(folder, entry.name)) : [join(folder, entry.name)],
  );

// A request with the path exactly as written: Playwright's request API
// normalises `..`, so it cannot send these.
const rawGet = (baseURL: string, path: string) =>
  new Promise<{ status: number; body: string }>((done, fail) => {
    const { hostname, port } = new URL(baseURL);
    request({ hostname, port, path, method: 'GET' }, (response) => {
      const chunks: Buffer[] = [];
      response.on('data', (chunk: Buffer) => chunks.push(chunk));
      response.on('end', () => done({ status: response.statusCode ?? 0, body: Buffer.concat(chunks).toString('utf8') }));
    })
      .on('error', fail)
      .end();
  });

test.describe('the test server', () => {
  test.skip(live, 'live: the site is served by GitHub, not by end2end/serve.mjs');

  test('the server answers a folder address with its index.html', async ({ request, baseURL }) => {
    for (const [address, file] of [
      ['', 'index.html'],
      ['style-guide/', 'style-guide/index.html'],
    ]) {
      const response = await request.get(`${baseURL}${address}`);
      expect(response.status(), address).toBe(200);
      expect(await response.text(), address).toBe(readFileSync(join(SITE, file), 'utf8'));
    }
  });

  test('the server gives each kind of file its content type, and the site holds no other kind', async ({
    request,
    baseURL,
  }) => {
    const byKind = new Map<string, string>();
    const unknown = new Set<string>();
    for (const file of filesOf(SITE)) {
      const kind = extname(file).toLowerCase();
      if (kind === '') continue; // licence files with no extension: no type is promised
      if (kind in EXPECTED_TYPES) byKind.set(kind, byKind.get(kind) ?? file);
      else unknown.add(kind);
    }
    expect([...unknown], 'kinds of file in the site that the server does not know').toEqual([]);
    expect(Object.keys(EXPECTED_TYPES).filter((kind) => !byKind.has(kind)), 'kinds with no file in the site').toEqual([]);

    for (const [kind, file] of byKind) {
      const address = file.slice(SITE.length + 1).split('/').map(encodeURIComponent).join('/');
      const response = await request.get(`${baseURL}${address}`);
      expect(response.status(), address).toBe(200);
      expect(response.headers()['content-type'], address).toBe(EXPECTED_TYPES[kind]);
    }
  });

  test('the server answers 404 for a file that does not exist', async ({ request, baseURL }) => {
    const response = await request.get(`${baseURL}no-such-file.html`);
    expect(response.status()).toBe(404);
  });

  test('the server refuses an address that climbs out of the site folder', async ({ baseURL }) => {
    const outside = readFileSync(join(ROOT, 'Cargo.toml'), 'utf8').split('\n')[0];
    expect(outside.length).toBeGreaterThan(0);
    for (const path of [
      '/../Cargo.toml',
      '/%2e%2e/Cargo.toml',
      '/%2e%2e%2fCargo.toml',
      '/..%5cCargo.toml',
      '/..\\Cargo.toml',
      '/%2e%2e/%2e%2e/etc/passwd',
      '/style-guide/../../Cargo.toml',
      '/%00/../Cargo.toml',
      '/%zz',
    ]) {
      const { status, body } = await rawGet(baseURL!, path);
      expect(status, path).not.toBe(200);
      expect(body, path).not.toContain(outside);
      expect(body, path).not.toContain('root:');
    }
  });

  test('the server listens on the loopback address only', async ({ baseURL }) => {
    const port = Number(new URL(baseURL!).port);
    const addresses = Object.values(networkInterfaces())
      .flatMap((list) => list ?? [])
      .filter((entry) => entry.family === 'IPv4' && !entry.internal)
      .map((entry) => entry.address);
    test.skip(addresses.length === 0, 'this machine has no network address besides the loopback');

    for (const host of addresses) {
      const outcome = await new Promise<string>((done) => {
        const socket = createConnection({ host, port, timeout: 3000 });
        socket.on('connect', () => (socket.destroy(), done('connected')));
        socket.on('error', (error: NodeJS.ErrnoException) => done(error.code ?? 'error'));
        socket.on('timeout', () => (socket.destroy(), done('timeout')));
      });
      expect(outcome, `connection to ${host}:${port}`).toBe('ECONNREFUSED');
    }
  });
});
