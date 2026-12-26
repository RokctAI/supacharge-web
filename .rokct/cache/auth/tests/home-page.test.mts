/*
 * Copyright (c) 2026 ROKCT INTELLIGENCE (PTY) LTD
 *
 * This program is free software: you can redistribute it and/or modify
 * it under the terms of the GNU Affero General Public License as published
 * by the Free Software Foundation, version 3.
 *
 * This program is distributed in the hope that it will be useful,
 * but WITHOUT ANY WARRANTY; without even the implied warranty of
 * MERCHANTABILITY or FITNESS FOR A PARTICULAR PURPOSE. See the
 * GNU Affero General Public License for more details.
 *
 * You should have received a copy of the GNU Affero General Public License
 * along with this program. If not, see <https://www.gnu.org/licenses/>.
 */
// app/(auth)/auth.config.ts: where a signed-in person goes on a site that
// names its own page in ROKCT_HOME_PAGE (supacharge.school has no /handson).

import assert from 'node:assert/strict';
import { it } from 'node:test';

delete process.env.ROKCT_SIGNED_IN_HOME;
process.env.NO_CHAT = '1';
process.env.ROKCT_HOME_PAGE = '/handson/all/lms';
const { authConfig } = await import('./auth.config.ts');

const go = (path: string, user: any = null) => {
  const nextUrl = new URL(path, 'https://site.invalid');
  const out: any = authConfig.callbacks.authorized({ auth: user ? { user } : null, request: { nextUrl, method: 'GET' } } as any);
  return out instanceof Response ? new URL(out.headers.get('location')!).pathname : out;
};
const pupil = { homePage: '/', roles: ['user'] };

it('a signed-in person starts on the page the site names, never on /handson', () => {
  assert.equal(go('/login', pupil), '/');
  assert.equal(go('/', pupil), '/handson/all/lms');
  assert.equal(go('/handson/all/lms', pupil), true);
});

it('a visitor still gets the front page, and the sign-in before the lessons', () => {
  assert.equal(go('/'), true);
  assert.equal(go('/handson/all/lms'), '/login');
});
