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
import assert from 'node:assert/strict';
import { it } from 'node:test';

import { acceptWords, learnerState, sameEmail, sixDigits } from './consent-rules.ts';

it('the server decides who opens lessons', () => {
  for (const learning of ['open', 'needs_parent', 'needs_birth_date'] as const) {
    assert.equal(learnerState('user', { has_partner: false, learning }), learning);
  }
});

it('a linked partner alone opens nothing', () => {
  assert.equal(learnerState('user', { has_partner: true, learning: 'needs_parent' }), 'needs_parent');
});

it('nothing opens when the server does not answer', () => {
  for (const said of [null, undefined, {}, { has_partner: true }, { learning: 'something new' }]) {
    assert.equal(learnerState('user', said), 'unknown');
  }
});

it('a parent has a page of their own, and staff are not asked for a parent', () => {
  assert.equal(learnerState('partner', null), 'parent');
  assert.equal(learnerState('System Manager', null), 'open');
});

it('a parent reads what went wrong in plain words', () => {
  for (const [server, words] of [
    ['Wrong password for the existing partner account.', /already have a parent account/],
    ['Please use the email address this code was sent to.', /numbers were sent to/],
    ['This pairing code is invalid, expired, or already used.', /six numbers don't work/],
    ['That student already has an accountability partner.', /already said yes/],
    ['An account with this email already exists.', /another account/],
    ['Too many wrong codes. Try again in a few minutes.', /ten minutes/],
    ['Traceback: something internal', /our side/],
    [null, /our side/],
  ] as [string | null, RegExp][]) assert.match(acceptWords(server), words);
});

it('six numbers are read however they are typed', () => {
  for (const typed of ['123456', ' 123 456 ', '123-456']) assert.equal(sixDigits(typed), '123456');
  for (const typed of ['', '12345', '1234567', 'abcdef']) assert.equal(sixDigits(typed), null);
});

it('a pupil cannot name their own address as the parent', () => {
  assert.equal(sameEmail('Neo@Example.invalid ', 'neo@example.invalid'), true);
  assert.equal(sameEmail('mum@example.invalid', 'neo@example.invalid'), false);
  assert.equal(sameEmail('', ''), false);
});
