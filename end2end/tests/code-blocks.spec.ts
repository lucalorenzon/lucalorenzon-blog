import { test, expect, type Locator, type Page } from '@playwright/test';
import { axeReport, COLUMN_WIDTHS, CONTRAST_RULES, VIEWPORTS, runAxe } from './support';

// Code blocks (Markdown code rendered as a component), on the style guide's
// code page, whose cases are written for these tests
// (content/style-guide/code.md):
//   - every block shows the "wrap" toggle at every column width, inside the
//     block at its top left, above the code: it covers no line of code and is
//     not cut; it stays in view when the code scrolls sideways
//   - the long line and the indented cases scroll sideways, the short block
//     and the block with a blank line fit; checking the toggle wraps the
//     lines, so nothing scrolls any more, and unchecking brings the scroll
//     back; a block that fits never scrolls, checked or not
//   - the toggle is reached with Tab and switched with Space, and its focus
//     outline is whole, not cut by the scroller's edge or the page's
//   - the toggle is an icon with no visible text, at least 24 by 24 px, with
//     the browser's tooltip on the label; to assistive technologies it stays a
//     checkbox named "Wrap long lines of code", with no description; off it is
//     the icon in the code accent, on the label is filled in the code accent
//     and the icon takes the code surface's colour (both themes)
//   - a wrapped line continues 4 columns deeper than its own indent, spaces
//     or tabs (the tab case must really wrap at 320)
//   - in forced colours mode the toggle is drawn in the reader's system colours
//   - copying the code gives the block's code, without anything of the
//     toggle (its name, its tooltip), whatever the case: tabs and the blank line included
//   - axe finds no accessibility violation inside the code blocks, and the
//     contrast holds (at two widths, see the end of the file)
// It checks what the reader sees, never how the page is built. A case is found
// by the title of its section: a block belongs to the section whose heading
// comes before it.

const PAGE = './style-guide/code.html';

// What each case puts to the test, and what it must show at each column
// width. Measured on the built page: the long line is about 1700 px (1890 px
// at the larger text), the nested and the tab cases 720 to 920 px, against a
// text column of 720 px at most; the short block and the blank-line block fit
// even at 320 (286 px).
type Case = { name: string; heading: string; scrollsAt: (width: number) => boolean };
const CASES: Case[] = [
  { name: 'long line', heading: 'A line longer than the column', scrollsAt: () => true },
  { name: 'short block', heading: 'A block that always fits', scrollsAt: () => false },
  { name: 'nested indentation', heading: 'Nested indentation', scrollsAt: () => true },
  { name: 'tabs', heading: 'Indentation made of tabs', scrollsAt: () => true },
  { name: 'blank line', heading: 'A blank line inside a block', scrollsAt: () => false },
];

async function open(page: Page, address: string) {
  await page.goto(address);
  await page.evaluate(() => document.fonts.ready);
}

// The block of a case: the first one after its section's heading, and before
// the next heading. A renamed heading or a missing block fails with the case's
// name.
async function blockOf(page: Page, { name, heading }: Case): Promise<Locator> {
  const quoted = JSON.stringify(heading);
  const block = page.locator(
    `xpath=//h2[normalize-space()=${quoted}]/following-sibling::div[contains(@class,'code-block')][1][preceding-sibling::h2[1][normalize-space()=${quoted}]]`,
  );
  expect(await block.count(), `case "${name}": no code block under the heading "${heading}"`).toBe(1);
  return block;
}

for (const { name, width, height } of COLUMN_WIDTHS) {
  test(`code cases at ${width}x${height} (${name}): each one scrolls or fits as written`, async ({ page }) => {
    await page.setViewportSize({ width, height });
    await open(page, PAGE);

    for (const c of CASES) {
      const block = await blockOf(page, c);
      const scroller = block.locator('.code-scroller');
      const toggle = block.locator('label');
      const input = block.locator('input');
      const overflows = () => scroller.evaluate((el) => el.scrollWidth > el.clientWidth);
      const scrolls = c.scrollsAt(width);

      await block.evaluate((el) => el.scrollIntoView({ block: 'center' }));
      expect(await overflows(), `${c.name}: ${scrolls ? 'scrolls sideways' : 'fits the column'}`).toBe(scrolls);
      await expect(toggle, `${c.name}: toggle visible`).toBeVisible();

      // Where the toggle is: inside the block, at its top left, above the code, and not cut.
      const place = () =>
        block.evaluate((el) => {
          const label = el.querySelector('label')!;
          const t = label.getBoundingClientRect();
          const code = el.querySelector('.code-text')!.getBoundingClientRect();
          const scrollerBox = el.querySelector('.code-scroller')!.getBoundingClientRect();
          const centre = document.elementFromPoint((t.left + t.right) / 2, (t.top + t.bottom) / 2);
          return {
            toggleBox: { left: t.left, top: t.top, right: t.right, bottom: t.bottom },
            code: { left: code.left, top: code.top, right: code.right, bottom: code.bottom },
            scroller: { left: scrollerBox.left, top: scrollerBox.top },
            hit: centre !== null && label.contains(centre),
            page: { width: window.innerWidth, height: window.innerHeight },
          };
        });
      const first = await place();
      const { toggleBox, code } = first;
      expect(toggleBox.bottom, `${c.name}: the toggle is above the code, covering no line`).toBeLessThanOrEqual(code.top);
      expect(Math.abs(toggleBox.left - first.scroller.left), `${c.name}: the toggle is at the top left`).toBeLessThanOrEqual(8);
      expect(Math.abs(toggleBox.top - first.scroller.top), `${c.name}: the toggle is at the top`).toBeLessThanOrEqual(8);
      expect(toggleBox.right - toggleBox.left, `${c.name}: toggle width`).toBeGreaterThanOrEqual(24);
      expect(toggleBox.bottom - toggleBox.top, `${c.name}: toggle height`).toBeGreaterThanOrEqual(24);
      expect(toggleBox.left, `${c.name}: the toggle is inside the page, left`).toBeGreaterThanOrEqual(0);
      expect(toggleBox.right, `${c.name}: the toggle is inside the page, right`).toBeLessThanOrEqual(first.page.width);
      expect(first.hit, `${c.name}: the toggle is not covered or clipped (its centre hits it)`).toBe(true);

      // Wrapping.
      await input.check();
      expect(await overflows(), `${c.name}: wrapped code does not scroll sideways`).toBe(false);
      await expect(toggle, `${c.name}: toggle visible while checked`).toBeVisible();
      await input.uncheck();
      expect(await overflows(), `${c.name}: unwrapped code ${scrolls ? 'scrolls sideways again' : 'still fits'}`).toBe(scrolls);
      await expect(toggle, `${c.name}: toggle visible once unchecked`).toBeVisible();

      // The toggle stays in view (sticky) while the code scrolls sideways.
      if (scrolls) {
        await scroller.evaluate((el) => (el.scrollLeft = el.scrollWidth));
        expect(await scroller.evaluate((el) => el.scrollLeft), `${c.name}: the code did scroll`).toBeGreaterThan(0);
        const after = await place();
        expect(Math.abs(after.toggleBox.left - after.scroller.left), `${c.name}: the toggle stays at the start of the scroller while scrolling`).toBeLessThanOrEqual(8);
        expect(after.hit, `${c.name}: the toggle is still not covered while scrolling`).toBe(true);
      }
    }

    expect(
      await page.evaluate(() => document.documentElement.scrollWidth > window.innerWidth),
      'the page does not scroll sideways',
    ).toBe(false);
  });
}

test('toggle of the code cases: Tab reaches it and Space switches it', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 568 });
  await open(page, PAGE);

  const input = (await blockOf(page, CASES[0])).locator('input');
  await input.scrollIntoViewIfNeeded();
  // Tab from the start of the page until the checkbox has focus.
  await page.evaluate(() => (document.activeElement as HTMLElement | null)?.blur());
  let reached = false;
  for (let i = 0; i < 200 && !reached; i++) {
    await page.keyboard.press('Tab');
    reached = await input.evaluate((el) => el === document.activeElement);
  }
  expect(reached, 'Tab reaches the toggle').toBe(true);
  expect(await input.isChecked()).toBe(false);
  await page.keyboard.press('Space');
  expect(await input.isChecked()).toBe(true);
  await page.keyboard.press('Space');
  expect(await input.isChecked()).toBe(false);
});

// Tab from the start of the page until the checkbox has focus.
async function tabTo(page: Page, input: Locator): Promise<boolean> {
  await input.scrollIntoViewIfNeeded();
  await page.evaluate(() => (document.activeElement as HTMLElement | null)?.blur());
  for (let i = 0; i < 200; i++) {
    await page.keyboard.press('Tab');
    if (await input.evaluate((el) => el === document.activeElement)) return true;
  }
  return false;
}

test('the focus outline of the wrap toggle is whole, not cut by the block or the page', async ({ page }) => {
  for (const { width, height } of [{ width: 320, height: 568 }, { width: 1280, height: 720 }]) {
    await page.setViewportSize({ width, height });
    await open(page, PAGE);
    const block = await blockOf(page, CASES[0]);
    const input = block.locator('input');
    expect(await tabTo(page, input), `${width}: Tab reaches the toggle`).toBe(true);

    const { outline, scroller, viewport } = await block.locator('label').evaluate((label) => {
      const style = getComputedStyle(label);
      const box = label.getBoundingClientRect();
      const grow = parseFloat(style.outlineWidth) + parseFloat(style.outlineOffset);
      const scrollerBox = label.closest('.code-scroller')!.getBoundingClientRect();
      return {
        outline: {
          drawn: style.outlineStyle !== 'none' && parseFloat(style.outlineWidth) > 0,
          left: box.left - grow,
          top: box.top - grow,
          right: box.right + grow,
          bottom: box.bottom + grow,
        },
        scroller: { left: scrollerBox.left, top: scrollerBox.top, right: scrollerBox.right, bottom: scrollerBox.bottom },
        viewport: { width: window.innerWidth, height: window.innerHeight },
      };
    });
    expect(outline.drawn, `${width}: the label draws the outline`).toBe(true);
    expect(outline.left, `${width}: outline inside the scroller, left`).toBeGreaterThanOrEqual(scroller.left);
    expect(outline.top, `${width}: outline inside the scroller, top`).toBeGreaterThanOrEqual(scroller.top);
    expect(outline.right, `${width}: outline inside the scroller, right`).toBeLessThanOrEqual(scroller.right);
    expect(outline.bottom, `${width}: outline inside the scroller, bottom`).toBeLessThanOrEqual(scroller.bottom);
    expect(outline.left, `${width}: outline inside the page, left`).toBeGreaterThanOrEqual(0);
    expect(outline.right, `${width}: outline inside the page, right`).toBeLessThanOrEqual(viewport.width);
    // The checkbox itself draws none: its own outline would be cut by the mask.
    expect(await input.evaluate((el) => getComputedStyle(el).outlineStyle)).toBe('none');
  }
});

test('the wrap toggle is an icon: no text, 24 px at least, a tooltip, still a named checkbox', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 568 });
  await open(page, PAGE);

  for (const c of CASES) {
    const block = await blockOf(page, c);
    const label = block.locator('label');
    await expect(label).toBeVisible();
    // No visible text: the label holds only the checkbox.
    expect((await label.innerText()).trim(), `${c.name}: no visible text`).toBe('');
    const box = (await label.boundingBox())!;
    expect(box.width, `${c.name}: width`).toBeGreaterThanOrEqual(24);
    expect(box.height, `${c.name}: height`).toBeGreaterThanOrEqual(24);
    // The tooltip is on the label, so the name is not read twice.
    await expect(label).toHaveAttribute('title', 'Wrap long lines of code');
    await expect(block.locator('input')).not.toHaveAttribute('title', /.*/);
  }

  const input = (await blockOf(page, CASES[0])).locator('input');
  const checkbox = (await blockOf(page, CASES[0])).getByRole('checkbox', { name: 'Wrap long lines of code', exact: true });
  await expect(checkbox).toHaveCount(1);
  await expect(input).not.toBeChecked();
  await expect(checkbox).toHaveAccessibleDescription('');
  await expect(checkbox).toHaveAccessibleName('Wrap long lines of code');
  await input.check();
  await expect(checkbox).toBeChecked();
  await expect(checkbox).toHaveAccessibleDescription('');
});

test('the wrap toggle off is the icon in the code accent; on, the label is filled and the icon takes the code surface', { tag: '@colours' }, async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 568 });
  await open(page, PAGE);
  const block = await blockOf(page, CASES[0]);
  const input = block.locator('input');
  const label = block.locator('label');
  const background = (el: Locator) => el.evaluate((node) => getComputedStyle(node).backgroundColor);
  // The theme's own colours, resolved by the browser.
  const colour = (name: string) =>
    page.evaluate((variable) => {
      const probe = document.createElement('span');
      probe.style.backgroundColor = `var(${variable})`;
      document.body.appendChild(probe);
      const resolved = getComputedStyle(probe).backgroundColor;
      probe.remove();
      return resolved;
    }, name);
  const accent = await colour('--color-accent-code');
  const surface = await colour('--color-code-surface');
  expect(accent).not.toBe(surface);

  expect(await background(input), 'off: the icon is in the code accent').toBe(accent);
  expect(await background(label), 'off: the label has no fill').toBe('rgba(0, 0, 0, 0)');

  await input.check();
  expect(await background(label), 'on: the label is filled in the code accent').toBe(accent);
  expect(await background(input), 'on: the icon takes the code surface').toBe(surface);
});

test('the wrap toggle in forced colours mode is drawn in the reader\'s system colours', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 568 });
  await page.emulateMedia({ forcedColors: 'active' });
  await open(page, PAGE);
  const block = await blockOf(page, CASES[0]);
  const input = block.locator('input');
  const label = block.locator('label');
  const read = (el: Locator) =>
    el.evaluate((node) => ({
      background: getComputedStyle(node).backgroundColor,
      adjust: getComputedStyle(node).getPropertyValue('forced-color-adjust'),
    }));
  // The system colours as the browser resolves them in this mode.
  const system = (name: string) =>
    page.evaluate((keyword) => {
      const probe = document.createElement('span');
      probe.style.color = keyword;
      document.body.appendChild(probe);
      const resolved = getComputedStyle(probe).color;
      probe.remove();
      return resolved;
    }, name);
  const canvasText = await system('CanvasText');
  const highlight = await system('Highlight');
  const highlightText = await system('HighlightText');

  const off = { input: await read(input), label: await read(label) };
  expect(off.input.adjust, 'the checkbox keeps its own drawing').toBe('none');
  expect(off.label.adjust, 'the label keeps its own drawing').toBe('none');
  expect(off.input.background, 'off: the icon is in CanvasText').toBe(canvasText);
  expect(off.label.background, 'off: the label has no fill').toBe('rgba(0, 0, 0, 0)');

  await input.check();
  const on = { input: await read(input), label: await read(label) };
  expect(on.input.background, 'on: the icon is in HighlightText').toBe(highlightText);
  expect(on.label.background, 'on: the label is filled in Highlight').toBe(highlight);
});

test('wrapped lines of the code cases continue 4 columns deeper than their indent', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 568 });
  await open(page, PAGE);

  for (const c of CASES) {
    const block = await blockOf(page, c);
    if (!c.scrollsAt(320)) continue;
    const { problems, wrapped } = await block.evaluate((el) => {
      const out: string[] = [];
      let wrappedLines = 0;
      const input = el.querySelector('input') as HTMLInputElement;
      input.checked = true;
      const advance = (() => {
        const probe = document.createElement('span');
        probe.style.cssText = 'position:absolute;visibility:hidden;white-space:pre;font:inherit';
        probe.textContent = '0'.repeat(100);
        el.querySelector('code')!.appendChild(probe);
        const w = probe.getBoundingClientRect().width / 100;
        probe.remove();
        return w;
      })();
      for (const line of Array.from(el.querySelectorAll('.code-line'))) {
        const text = line.textContent!.replace(/\n$/, '');
        // The indent in columns: a tab goes to the next multiple of 4.
        let indent = 0;
        for (const ch of text) {
          if (ch === ' ') indent += 1;
          else if (ch === '\t') indent = (Math.floor(indent / 4) + 1) * 4;
          else break;
        }
        const range = document.createRange();
        range.selectNodeContents(line);
        const rects = Array.from(range.getClientRects()).filter((r) => r.width > 0);
        // One x per rendered row: the leftmost rect of each distinct top.
        const rows = new Map<number, number>();
        for (const r of rects) {
          const top = Math.round(r.top);
          rows.set(top, Math.min(rows.get(top) ?? Infinity, r.left));
        }
        const origin = line.getBoundingClientRect().left;
        const xs = Array.from(rows.entries()).sort((a, b) => a[0] - b[0]).map(([, x]) => (x - origin) / advance);
        if (xs.length > 1) wrappedLines++;
        xs.slice(1).forEach((x, i) => {
          if (Math.abs(x - (indent + 4)) > 0.1) {
            out.push(`segment ${i + 2} of "${text.slice(0, 30)}" starts at column ${x.toFixed(2)}, expected ${indent + 4}`);
          }
        });
        if (xs.length > 0 && Math.abs(xs[0]) > 0.1) out.push(`first segment of "${text.slice(0, 30)}" starts at column ${xs[0].toFixed(2)}`);
      }
      input.checked = false;
      return { problems: out, wrapped: wrappedLines };
    });
    expect(problems, c.name).toEqual([]);
    // The check above is worth something only if the case really wraps.
    if (c.name === 'nested indentation' || c.name === 'tabs') {
      expect(wrapped, `${c.name}: has an indented line that wraps at 320`).toBeGreaterThan(0);
    }
  }
});

test('copying the code of the cases gives the code as written', async ({ page }) => {
  await page.setViewportSize({ width: 320, height: 568 });
  await open(page, PAGE);

  for (const wrapped of [false, true]) {
    for (const c of CASES) {
      const block = await blockOf(page, c);
      if (wrapped) await block.locator('input').check();
      const { selected, source } = await block.evaluate((el) => {
        const code = el.querySelector('code')!;
        const range = document.createRange();
        range.selectNodeContents(code);
        const selection = window.getSelection()!;
        selection.removeAllRanges();
        selection.addRange(range);
        return { selected: selection.toString(), source: Array.from(code.querySelectorAll('.code-line')).map((l) => l.textContent).join('') };
      });
      // What the browser copies: the code, with no toggle text, no extra blank
      // line. Chromium leaves out the last line break of the selection and WebKit
      // keeps it: only that one is allowed to differ.
      expect(selected.replace(/\n$/, ''), `${c.name}${wrapped ? ' (wrapped)' : ''}`).toBe(source.replace(/\n$/, ''));
      // Nothing of the toggle leaks into the copy: not its name, not its tooltip.
      expect(selected).not.toContain('Wrap long lines of code');
      expect(selected).not.toMatch(/\n\n\n/);
    }
  }
});

// Accessibility of the components, with axe limited to the component.
// Per ADR-004 a component is checked once, on the case that stresses it most:
// the style guide's code page shows, at both widths, blocks that scroll and
// blocks that fit, each with its wrap toggle. The contrast rules are a test of their own,
// tagged @colours, to run in both themes.
const AXE_WIDTHS = VIEWPORTS.filter(({ name }) => ['iPhone SE', 'iPad Mini'].includes(name));

for (const { name, width, height } of AXE_WIDTHS) {
  const where = `of the style guide's code page at ${width}x${height} (${name})`;

  test(`accessibility of the code blocks ${where}`, async ({ page }) => {
    await page.setViewportSize({ width, height });
    await open(page, PAGE);
    const { violations } = await runAxe(page, 'rules', { scope: '.code-block' });
    expect(violations, `accessibility violations:\n${axeReport(violations)}`).toEqual([]);
  });

  test(`contrast of the code blocks ${where}`, { tag: '@colours' }, async ({ page }) => {
    await page.setViewportSize({ width, height });
    await open(page, PAGE);
    const { violations, passes } = await runAxe(page, 'contrast', { scope: '.code-block' });
    expect(violations, `accessibility violations:\n${axeReport(violations)}`).toEqual([]);
    for (const id of CONTRAST_RULES) {
      expect(passes.map((r) => r.id), `axe did not evaluate the rule ${id}`).toContain(id);
    }
  });
}
